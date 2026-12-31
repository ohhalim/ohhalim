"""프로필 README에 쓰는 SVG를 GitHub 데이터로 다시 그린다. 표준 라이브러리만 사용."""
import json
import math
import os
import pathlib
import urllib.request
from html import escape

LOGIN = "ohhalim"
OUT = pathlib.Path(__file__).resolve().parent.parent / "assets"
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI','Apple SD Gothic Neo','Noto Sans KR','Malgun Gothic',sans-serif"
W = 410

QUERY = """query($login:String!){user(login:$login){
  createdAt followers{totalCount}
  contributionsCollection{
    contributionCalendar{totalContributions weeks{contributionDays{date weekday contributionCount contributionLevel}}}
    commitContributionsByRepository(maxRepositories:100){
      contributions{totalCount}
      repository{name isPrivate owner{login} primaryLanguage{name color}}}}}}"""

THEMES = {
    "dark": dict(fg="#e6edf3", sub="#8b949e", line="#30363d", card="#0d1117", link="#58a6ff", key="#c9d1d9", black="#010409",
                 warm="#e3b341", alert="#e3b341", cool="#58a6ff", up="#3fb950", ramp=["#21262d", "#0e4429", "#006d32", "#26a641", "#39d353"]),
    "light": dict(fg="#1f2328", sub="#59636e", line="#d1d9e0", card="#ffffff", link="#0969da", key="#ffffff", black="#24292f",
                  warm="#d4a72c", alert="#9a6700", cool="#54aeff", up="#1a7f37", ramp=["#ebedf0", "#9be9a8", "#40c463", "#30a14e", "#216e39"]),
}
MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
# 카드에 들어가는 문구. 언어를 더하려면 여기에 한 벌을 추가한다
TEXT = {
    "en": dict(
        joined=lambda y, m, n: f"Joined {MONTHS[m - 1]} {y} · {n} followers",
        year=lambda n: f"{n:,} contributions in the past year",
        langs="Commit languages", langs_note="past-year commits by repo's main language",
        calendar="Contribution calendar", label_x=268,
        rows=lambda cur, best, peak, avg: [("Current streak", f"{cur} days"), ("Longest streak", f"{best} days"),
                                           ("Busiest day", f"{peak:,}"), ("Daily average", f"{avg:.1f}")],
        stats_title=f"{LOGIN} GitHub stats", commits=lambda n: f"{n:,} commits in the past year",
        target="Price alert",
        improv=("Train Your Own Realtime Jazz Improviser", "",
                ["Play chords with your left hand, and the AI", "improvises the right-hand solo in real time."]),
        membershipflow=("MembershipFlow", "Live · membershipflow.site",
                        ["Tracks golf membership prices from 6 exchanges", "daily and alerts you when your target is hit."])),
    "ko": dict(
        joined=lambda y, m, n: f"{y}년 {m}월 가입 · 팔로워 {n}",
        year=lambda n: f"최근 1년 기여 {n:,}회",
        langs="커밋 언어", langs_note="최근 1년 커밋 수 · 저장소 주 언어 기준",
        calendar="기여 달력", label_x=290,
        rows=lambda cur, best, peak, avg: [("연속 기여", f"{cur}일"), ("최장 연속", f"{best}일"),
                                           ("하루 최다", f"{peak:,}회"), ("하루 평균", f"{avg:.1f}회")],
        stats_title=f"{LOGIN} GitHub 통계", commits=lambda n: f"최근 1년 커밋 {n:,}",
        target="목표가 도달 알림",
        improv=("Train Your Own Realtime Jazz Improviser", "",
                ["왼손으로 코드를 치면 AI가 오른손 솔로를", "실시간으로 이어서 연주합니다."]),
        membershipflow=("MembershipFlow", "운영 중 · membershipflow.site",
                        ["골프 회원권 거래소 6곳의 시세를 매일 모아", "차트로 보여주고, 목표가에 닿으면 알립니다."])),
}
LEVELS = ["NONE", "FIRST_QUARTILE", "SECOND_QUARTILE", "THIRD_QUARTILE", "FOURTH_QUARTILE"]


def fetch():
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": LOGIN}}).encode(),
        headers={"Authorization": f"bearer {os.environ['GITHUB_TOKEN']}", "User-Agent": "profile-readme"},
    )
    with urllib.request.urlopen(req, timeout=30) as res:
        body = json.load(res)
    if body.get("errors"):  # 실패하면 여기서 멈춰 기존 그림을 그대로 둔다
        raise SystemExit(body["errors"])
    return body["data"]["user"]


def streaks(counts):
    best = run = 0
    for c in counts:
        run = run + 1 if c else 0
        best = max(best, run)
    tail = counts if counts[-1] else counts[:-1]  # 오늘 아직 기여가 없으면 어제까지로 센다
    current = 0
    for c in reversed(tail):
        if not c:
            break
        current += 1
    return current, best


def text(x, y, s, size=12, fill="", weight=400, anchor="start"):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{weight}" text-anchor="{anchor}">{escape(s)}</text>'


def svg(h, title, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" role="img" '
            f'font-family="{FONT}"><title>{escape(title)}</title>{"".join(body)}</svg>\n')


def shade(color, k):
    return "#" + "".join(f"{round(int(color[i:i + 2], 16) * k):02x}" for i in (1, 3, 5))


def calendar(weeks, t, ox, oy, w=6.1, h=3.3, tall=36):
    peak = max(d["contributionCount"] for wk in weeks for d in wk["contributionDays"]) or 1
    out = []
    for i, wk in enumerate(weeks):
        for d in wk["contributionDays"]:
            j, n = d["weekday"], d["contributionCount"]
            z = 1 + tall * math.sqrt(n / peak) if n else 0
            x, y = ox + (i - j) * w, oy + (i + j) * h - z
            c = t["ramp"][LEVELS.index(d["contributionLevel"])]
            a, b = w * .92, h * .92
            if z:
                out.append(f'<path fill="{shade(c, .62)}" d="M{x - a:.1f} {y:.1f}l{a:.1f} {b:.1f}v{z:.1f}l{-a:.1f} {-b:.1f}z"/>')
                out.append(f'<path fill="{shade(c, .8)}" d="M{x + a:.1f} {y:.1f}l{-a:.1f} {b:.1f}v{z:.1f}l{a:.1f} {-b:.1f}z"/>')
            out.append(f'<path fill="{c}" d="M{x:.1f} {y - b:.1f}l{a:.1f} {b:.1f}l{-a:.1f} {b:.1f}l{-a:.1f} {-b:.1f}z"/>')
    return out


def stats(user, repos, t, L):
    cal = user["contributionsCollection"]["contributionCalendar"]
    days = [d for wk in cal["weeks"] for d in wk["contributionDays"]]
    counts = [d["contributionCount"] for d in days]
    current, best = streaks(counts)
    y, m = user["createdAt"][:7].split("-")
    b = [text(4, 24, LOGIN, 18, t["link"], 600),
         text(4, 46, L["joined"](y, int(m), user["followers"]["totalCount"]), 12, t["sub"])]
    for i, d in enumerate(days[-14:]):
        c = t["ramp"][LEVELS.index(d["contributionLevel"])]
        b.append(f'<rect x="{212 + i * 14}" y="12" width="11" height="11" rx="2" fill="{c}"/>')
    b.append(text(405, 46, L["year"](cal["totalContributions"]), 12, t["sub"], anchor="end"))

    langs = {}
    for r in repos:
        lang = r["repository"]["primaryLanguage"]
        if lang:
            n, c = langs.get(lang["name"], (0, lang["color"] or t["sub"]))
            langs[lang["name"]] = (n + r["contributions"]["totalCount"], c)
    top = sorted(langs.items(), key=lambda kv: -kv[1][0])[:4]
    total = sum(n for n, _ in langs.values()) or 1
    b += [text(4, 86, L["langs"], 14, t["link"], 600),
          text(405, 86, L["langs_note"], 11, t["sub"], anchor="end"),
          f'<clipPath id="bar"><rect x="4" y="98" width="402" height="8" rx="4"/></clipPath>',
          f'<g clip-path="url(#bar)"><rect x="4" y="98" width="402" height="8" fill="{t["line"]}"/>']
    x = 4.0
    for _, (n, c) in top:
        b.append(f'<rect x="{x:.1f}" y="98" width="{402 * n / total:.1f}" height="8" fill="{c}"/>')
        x += 402 * n / total
    b.append("</g>")
    for i, (name, (n, c)) in enumerate(top):
        cx, cy = 4 + (i % 2) * 210, 128 + (i // 2) * 21
        b += [f'<circle cx="{cx + 5}" cy="{cy - 4}" r="4.5" fill="{c}"/>', text(cx + 17, cy, name, 12, t["fg"]),
              text(cx + 192, cy, f"{100 * n / total:.1f}%", 12, t["sub"], anchor="end")]

    b.append(text(4, 192, L["calendar"], 14, t["link"], 600))
    b += calendar(cal["weeks"], t, 43, 232)
    for i, (k, v) in enumerate(L["rows"](current, best, max(counts), sum(counts) / len(counts))):
        b += [text(L["label_x"], 192 + i * 20, k, 12, t["sub"]), text(405, 192 + i * 20, v, 12, t["fg"], 600, "end")]
    return svg(448, L["stats_title"], b)


def art_piano(t, L):
    """왼손 코드(파랑)와 그 위로 이어지는 오른손 솔로(노랑)를 그린 장식."""
    b, x0, y0, kw = [], 24, 170, 15.1
    lit = {2: t["cool"], 4: t["cool"], 6: t["cool"], 13: t["warm"], 16: t["warm"], 19: t["warm"]}
    for i in range(24):
        b.append(f'<rect x="{x0 + i * kw:.1f}" y="{y0}" width="{kw - 1.2:.1f}" height="34" rx="2" fill="{lit.get(i, t["key"])}" stroke="{t["line"]}" stroke-width=".8"/>')
    for i in range(23):
        if i % 7 not in (2, 6):
            b.append(f'<rect x="{x0 + (i + 1) * kw - 5:.1f}" y="{y0}" width="8.6" height="20" rx="1.5" fill="{t["black"]}"/>')
    for i, y, w in [(2, 154, 40), (4, 146, 40), (6, 138, 40)]:
        b.append(f'<rect x="{x0 + i * kw:.1f}" y="{y}" width="{w}" height="4" rx="2" fill="{t["cool"]}"/>')
    for k, (i, y) in enumerate([(11, 156), (12, 150), (13.2, 143), (14.2, 148), (15.2, 140), (16.4, 134), (17.6, 141), (18.8, 147), (20, 138), (21.2, 132), (22.3, 139)]):
        b.append(f'<rect x="{x0 + i * kw:.1f}" y="{y}" width="{10 + k % 3 * 3}" height="4" rx="2" fill="{t["warm"]}"/>')
    return b


def art_chart(t, L):
    """시세가 목표가 선에 닿는 순간을 그린 장식. 실제 시세가 아니다."""
    pts = [(24, 196), (52, 190), (80, 193), (108, 182), (136, 185), (164, 174), (192, 178), (220, 166), (248, 169), (276, 157), (304, 146)]
    line = " ".join(f"{x},{y}" for x, y in pts)
    return [f'<polygon points="24,206 {line} 304,206" fill="{t["up"]}" opacity=".14"/>',
            f'<line x1="24" y1="146" x2="386" y2="146" stroke="{t["warm"]}" stroke-width="1.2" stroke-dasharray="4 4"/>',
            f'<polyline points="{line}" fill="none" stroke="{t["up"]}" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round"/>',
            f'<circle cx="304" cy="146" r="9" fill="{t["up"]}" opacity=".25"/><circle cx="304" cy="146" r="4" fill="{t["up"]}"/>',
            text(386, 164, L["target"], 11, t["alert"], 600, "end")]


def card(copy, stack, commits, art, t, L):
    title, note, lines = copy
    b = [f'<rect x=".5" y=".5" width="{W - 1}" height="219" rx="10" fill="{t["card"]}" stroke="{t["line"]}"/>',
         text(24, 34, title, 16, t["link"], 600)]
    if note:
        b.append(text(386, 34, note, 11, t["sub"], anchor="end"))
    b += [text(24, 60 + i * 20, s, 13, t["fg"]) for i, s in enumerate(lines)]
    b += [text(24, 106, stack, 11.5, t["sub"]), text(386, 106, L["commits"](commits), 11.5, t["sub"], anchor="end")]
    return svg(220, title, b + art(t, L))


def main():
    user = fetch()
    repos = [r for r in user["contributionsCollection"]["commitContributionsByRepository"] if not r["repository"]["isPrivate"]]

    def commits(*names):
        found = {r["repository"]["name"]: r["contributions"]["totalCount"] for r in repos
                 if r["repository"]["owner"]["login"] == LOGIN and r["repository"]["name"] in names}
        if missing := set(names) - set(found):  # 저장소 이름이 바뀌면 0을 그리지 않고 멈춘다
            raise SystemExit(f"repository not found: {sorted(missing)}")
        return sum(found.values())

    OUT.mkdir(exist_ok=True)
    for lang, L in TEXT.items():
        for name, t in THEMES.items():
            files = {
                "stats": stats(user, repos, t, L),
                "improv": card(L["improv"], "Python · Aria + LoRA · MLX",
                               commits("train-your-own-realtime-jazz-improviser"), art_piano, t, L),
                "membershipflow": card(L["membershipflow"], "Java · Spring Boot · Next.js",
                                       commits("MembershipFlow", "MembershipFlow-front", "MembershipFlow-observability"),
                                       art_chart, t, L),
            }
            for key, content in files.items():
                (OUT / f"{key}-{lang}-{name}.svg").write_text(content, encoding="utf-8")


if __name__ == "__main__":
    main()
