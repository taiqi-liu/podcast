#!/usr/bin/env python3
"""Build podcast RSS feed for jsDelivr mirror from episodes.json in repo."""
import json, os, html
from email.utils import format_datetime
from datetime import datetime, timezone

BASE = "https://cdn.jsdelivr.net/gh/taiqi-liu/podcast@main"
HERE = os.path.dirname(os.path.abspath(__file__))

def main():
    eps = json.load(open(os.path.join(HERE, "episodes.json"), encoding="utf-8"))
    items = []
    for e in sorted(eps, key=lambda x: x["date"], reverse=True):
        dt = datetime.fromisoformat(e["date"]).replace(tzinfo=timezone.utc)
        items.append(f"""<item>
<title>{html.escape(e['title'])}</title>
<description>{html.escape(e.get('description',''))}</description>
<pubDate>{format_datetime(dt)}</pubDate>
<enclosure url="{BASE}/episodes/{e['file']}" length="{e['size']}" type="audio/mpeg"/>
<guid isPermaLink="false">{e['file']}</guid>
<itunes:duration>{e.get('duration','')}</itunes:duration>
</item>""")
    feed = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:itunes="http://www.itunes.com/dtds/podcast-1.0.dtd">
<channel>
<title>全球经济与AI晨报</title>
<link>{BASE}/feed.rss</link>
<language>zh-CN</language>
<description>每天早上 10 分钟：全球与中国经济要点、国外投行观点、一个指标讲透、AI 发展。</description>
<itunes:author>Vela + Alex</itunes:author>
<itunes:image href="{BASE}/cover.jpg"/>
<image><url>{BASE}/cover.jpg</url><title>全球经济与AI晨报</title><link>{BASE}/feed.rss</link></image>
{chr(10).join(items)}
</channel>
</rss>
"""
    open(os.path.join(HERE, "feed.rss"), "w", encoding="utf-8").write(feed)
    print(f"feed.rss: {len(eps)} episodes")

if __name__ == "__main__":
    main()
