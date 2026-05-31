import re
import math
from django.core.management.base import BaseCommand, CommandError
from django.utils import timezone
from apps.articles.models import Article
import requests
from newspaper import Article as NewspaperArticle

# Small stopword list (Indonesian + English common words)
STOPWORDS = set("""
dan di ke yang untuk pada ini adalah dari oleh dengan tidak yang yang itu pada
the and a to of in is that it for on as are was were be by this which or an
""".split())

SENTENCE_SPLIT_RE = re.compile(r'(?<=[.!?])\s+')
WORD_RE = re.compile(r"\w+", re.UNICODE)


def summarize_text(text, target_sentences=10):
    # split into sentences
    sentences = [s.strip() for s in SENTENCE_SPLIT_RE.split(text) if s.strip()]
    if len(sentences) <= target_sentences:
        return '\n'.join(sentences)

    # compute word frequencies
    freqs = {}
    for word in WORD_RE.findall(text.lower()):
        if word in STOPWORDS:
            continue
        freqs[word] = freqs.get(word, 0) + 1

    # score sentences
    scores = []
    for i, sent in enumerate(sentences):
        words = WORD_RE.findall(sent.lower())
        if not words:
            scores.append((i, 0))
            continue
        score = 0
        for w in words:
            score += freqs.get(w, 0)
        score = score / math.sqrt(len(words))
        scores.append((i, score))

    # choose top sentences
    scores.sort(key=lambda x: x[1], reverse=True)
    top_idx = sorted([i for i, s in scores[:target_sentences]])
    summary_sentences = [sentences[i] for i in top_idx]
    return '\n'.join(summary_sentences)


class Command(BaseCommand):
    help = 'Import external article URLs and create Article entries with long summaries (8-12 sentences)'

    def add_arguments(self, parser):
        parser.add_argument('urls', nargs='+', type=str, help='One or more article URLs to import')
        parser.add_argument('--sentences', type=int, default=10, help='Target sentences for summary (8-12 recommended)')

    def handle(self, *args, **options):
        urls = options['urls']
        target = options['sentences']
        if target < 1:
            raise CommandError('sentences must be > 0')

        for url in urls:
            self.stdout.write(f'Processing: {url}')
            try:
                # Use newspaper to download and parse
                art = NewspaperArticle(url)
                art.download()
                art.parse()
            except Exception as e:
                self.stdout.write(self.style.WARNING(f'Newspaper failed for {url}: {e}'))
                # fallback: try requests and grab meta description or plain text
                try:
                    r = requests.get(url, timeout=15)
                    page_text = r.text
                    # crude extract: remove tags
                    cleaned = re.sub('<[^<]+?>', ' ', page_text)
                    content = cleaned
                    title = url
                    source_name = ''
                except Exception as e2:
                    self.stdout.write(self.style.ERROR(f'Failed to fetch {url}: {e2}'))
                    continue
            else:
                content = art.text or ''
                title = art.title or url
                source_name = art.source_url or ''

            if not content or len(content.strip()) < 200:
                # try to extract meta description
                try:
                    r = requests.get(url, timeout=15)
                    m = re.search(r"<meta\s+name=[\"']description[\"']\s+content=[\"']([^\"']+)[\"']", r.text, re.I)
                    if m:
                        content = m.group(1)
                except Exception:
                    pass

            summary = summarize_text(content, target_sentences=target)

            # create Article record
            article = Article(
                title=title[:180],
                excerpt=(summary.split('\n')[0][:280] if summary else (content[:280] if content else '')),
                content=content,
                source_url=url,
                source_name=source_name or url,
                summary=summary,
                is_published=True,
                published_at=timezone.now(),
                imported=True,
            )
            article.save()
            self.stdout.write(self.style.SUCCESS(f'Imported: {article.title}'))
 