#!/usr/bin/env python3
"""Check that every page states the same app status and that its links resolve.

Usage (from the repository root, no dependencies):
    python3 scripts/check_site.py

STATUS below is the one place that says where each app is available. When a
release changes it, edit STATUS first, run this script, then fix the pages it
names. Labels: Live (in the store), Public beta (anyone can join), Closed beta
(request access), In review (TestFlight link posted, Apple has not approved it yet), Coming soon, and None for
a platform with no version.
It reads local files only and does not check that store links answer.
"""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LIVE, PUBLIC, CLOSED, SOON = 'Live', 'Public beta', 'Closed beta', 'Coming soon'
REVIEW = 'In review'
AFTER_APPROVAL = 'opens once Apple approves'

# folder: (Android, iPhone) as shown on the home page cards, in card order.
STATUS = {
    'ragafy': (LIVE, LIVE),
    'zeetquest': (LIVE, LIVE),
    'music-note-trainer': (LIVE, None),
    'recall': (CLOSED, PUBLIC),
    'againlings': (CLOSED, PUBLIC),
    'tidewatchers': (CLOSED, PUBLIC),
}

PLAY = 'https://play.google.com/store/apps/details?id='
PACKAGES = {
    'ragafy': 'dev.balaji.music_learning_app',
    'zeetquest': 'org.zeetapps.kids_brain_boost',
    'music-note-trainer': 'com.musicnotetrainer.music_note_trainer',
    'recall': 'com.zeetapps.journalapp',
    'againlings': 'org.zeetapps.againlings',
    'tidewatchers': 'org.zeetapps.tidewatchers',
}
TESTFLIGHT = {
    'ragafy': 'https://testflight.apple.com/join/hSA429pU',
    'recall': 'https://testflight.apple.com/join/e6rQhamm',
    'againlings': 'https://testflight.apple.com/join/pRqDkV6v',
    'tidewatchers': 'https://testflight.apple.com/join/XbZV762N',
}
APP_STORE = {
    'ragafy': 'https://apps.apple.com/app/id6817952468',
}
# Apps whose beta card offers a TestFlight build although the app itself is live.
FULL_BETA = {'ragafy'}


def read(path):
    return (ROOT / path).read_text(encoding='utf-8')


def hrefs(html):
    return re.findall(r'href="([^"]+)"', html)


def beta_card(folder):
    page = read('beta/index.html')
    start = page.index(f'id="{folder}"')
    end = page.find('<div class="app"', start)
    return page[start:end if end > 0 else page.index('</section>', start)]


class SiteStatus(unittest.TestCase):
    def test_home_cards_show_status_per_platform_live_apps_first(self):
        cards = re.findall(r'<a class="app" href="([^/"]+)/">(.*?)</a>', read('index.html'), re.S)
        self.assertEqual([folder for folder, _ in cards], list(STATUS))
        for folder, body in cards:
            android, iphone = STATUS[folder]
            expected = [f'Android · {android}']
            if iphone:
                expected.append(f'iPhone · {iphone}')
            self.assertEqual(re.findall(r'<span class="chip[^"]*">([^<]+)</span>', body), expected, folder)

    def test_only_live_apps_link_to_a_public_play_listing(self):
        for page in ROOT.rglob('index.html'):
            for link in hrefs(page.read_text(encoding='utf-8')):
                if link.startswith(PLAY):
                    package = link[len(PLAY):].split('&')[0]
                    live = [PACKAGES[f] for f, (android, _) in STATUS.items() if android == LIVE]
                    self.assertIn(package, live, f'{page.relative_to(ROOT)} links an unlisted app')

    def test_each_app_page_states_status_and_links_where_to_get_it(self):
        for folder, (android, iphone) in STATUS.items():
            page = read(f'{folder}/index.html')
            if folder != 'ragafy':
                states = re.findall(r'<span class="state[^"]*">([^<]+)</span>', page)
                for label in (android, iphone):
                    if label:
                        self.assertIn(label, states, folder)
            links = hrefs(page)
            if android == LIVE:
                self.assertIn(PLAY + PACKAGES[folder], links, folder)
            if android == CLOSED:
                self.assertTrue(any(l.startswith(f'../beta/#{folder}') for l in links), folder)
            if iphone in (PUBLIC, REVIEW):
                self.assertIn(TESTFLIGHT[folder], links, folder)
            if iphone == REVIEW:
                self.assertIn(AFTER_APPROVAL, page, folder)
            if iphone == LIVE:
                self.assertTrue(any(l.startswith('https://apps.apple.com/') for l in links), folder)

    def test_beta_cards_request_android_access_before_joining(self):
        for folder, (android, iphone) in STATUS.items():
            if CLOSED not in (android, iphone) and folder != 'ragafy':
                continue
            card = beta_card(folder)
            request = card.index('1. Request access')
            join = card.index('2. Join on Android')
            self.assertLess(request, join, folder)
            self.assertIn(f'https://play.google.com/apps/testing/{PACKAGES[folder]}', hrefs(card))
            self.assertEqual(TESTFLIGHT.get(folder) in hrefs(card),
                             iphone in (PUBLIC, REVIEW) or folder in FULL_BETA, folder)
            if iphone == SOON:
                self.assertIn('Coming soon', card, folder)
            if iphone == REVIEW:
                self.assertIn(AFTER_APPROVAL, card, folder)

    def test_ragafy_beta_is_named_full_and_free_needs_no_invitation(self):
        card = beta_card('ragafy')
        for text in ('Ragafy Full (beta)', 'no invitation needed', 'Android · Closed beta',
                     'iPhone · Public beta', 'erase your practice history'):
            self.assertIn(text, card)
        self.assertIn(PLAY + PACKAGES['ragafy'], hrefs(card))
        self.assertIn(APP_STORE['ragafy'], hrefs(card))
        self.assertIn('On iPhone the TestFlight beta also replaces', card)

    def test_ragafy_page_offers_both_stores_and_the_full_betas(self):
        page = read('ragafy/index.html')
        free = page.split('id="free"', 1)[1].split('</section>', 1)[0]
        full = page.split('id="full-beta"', 1)[1].split('</section>', 1)[0]
        self.assertIn('Available now on Android, iPhone and iPad', free)
        self.assertIn(PLAY + PACKAGES['ragafy'], hrefs(free))
        self.assertIn(APP_STORE['ragafy'], hrefs(free))
        self.assertIn('Available for beta testing', full)
        self.assertIn('Android closed beta', full)
        self.assertIn('iPhone and iPad public beta', full)
        self.assertIn(TESTFLIGHT['ragafy'], hrefs(full))
        self.assertIn('../beta/#ragafy', hrefs(full))
        self.assertNotIn('coming soon', page.lower())

    def test_review_note_only_while_an_app_is_in_review(self):
        if any(REVIEW in platforms for platforms in STATUS.values()):
            return
        for page in ROOT.rglob('index.html'):
            html = page.read_text(encoding='utf-8')
            for text in (AFTER_APPROVAL, REVIEW + '<', 'not accepting testers'):
                self.assertNotIn(text, html, f'{page.relative_to(ROOT)}')

    def test_home_beta_band_offers_every_public_iphone_beta(self):
        page = read('index.html')
        band = page[page.index('<aside class="beta-band"'):page.index('</aside>')]
        self.assertIn('Try Ragafy Full, ZeetRecall, Againlings and Tidewatchers on Android or iPhone.', band)

    def test_tidewatchers_mission_count(self):
        page = read('tidewatchers/index.html')
        self.assertIn('50 missions in five story chapters', page)
        self.assertNotIn('20 missions', page)
        self.assertNotIn('30 missions', page)

    def test_local_links_and_anchors_resolve(self):
        for page in ROOT.rglob('index.html'):
            html = page.read_text(encoding='utf-8')
            for link in hrefs(html) + re.findall(r'src="([^"]+)"', html):
                if re.match(r'(https?|mailto):', link):
                    continue
                path, _, anchor = link.partition('#')
                target = (page.parent / path).resolve() if path else page
                if target.is_dir():
                    target = target / 'index.html'
                self.assertTrue(target.is_file(), f'{page.relative_to(ROOT)}: {link}')
                if anchor:
                    self.assertIn(f'id="{anchor}"', target.read_text(encoding='utf-8'),
                                  f'{page.relative_to(ROOT)}: {link}')


if __name__ == '__main__':
    unittest.main(verbosity=2)
