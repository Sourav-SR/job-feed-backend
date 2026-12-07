"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, re

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

def load(path="data/jobs.json"):
    with open(path) as f:
        return json.load(f)

def normalize_city(city):
    c = city.strip().casefold()
    return CITY_ALIASES.get(c, c.title())

def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = experience.lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return min(map(int, nums)) if nums else None

def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1

def dedupe(jobs):
    """Removes the same post listed twice (same company + title + city)."""
    from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode
    seen, out = set(), []
    for j in jobs:
        u = urlsplit(j["url"])
        url = urlunsplit((u.scheme.lower(), u.netloc.lower(), u.path, urlencode([(k, v) for k, v in parse_qsl(u.query) if not k.lower().startswith("utm_")]), ""))
        k = (j["company"].casefold(), j["title"].casefold(), j["city"].casefold(), url)
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out

def fresher_feed(jobs):
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs) if is_fresher(j)]


def search(jobs, city=None, role_contains=None, fresher_only=True):
    results = dedupe(jobs)

    if city:
        target_city = normalize_city(city)
        results = [j for j in results if normalize_city(j["city"]) == target_city]

    if role_contains:
        role = role_contains.casefold()
        results = [j for j in results if role in j["title"].casefold()]

    if fresher_only:
        results = [j for j in results if is_fresher(j)]

    return sorted(results, key=lambda j: j["posted_on"], reverse=True)
