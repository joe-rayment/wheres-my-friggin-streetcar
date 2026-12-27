#!/usr/bin/env python3
"""Packs the streets drawn under the radar into web/streets.js (which the build puts in the page): those with streetcar tracks on them or a subway or LRT line along them,
and other main streets to find your way by; whole, one line each. Run by hand (needs shapely); the result is committed and nothing asks a map service for anything.

  python3 tools/build_streets.py centreline.csv   "Centreline - Version 2 - 4326.csv" from the City of Toronto's Toronto Centreline (TCL):
                                                  https://open.toronto.ca/dataset/toronto-centreline-tcl/
Contains information licensed under the Open Government Licence – Toronto."""
import csv, gzip, json, math, sys
from shapely.geometry import LineString, shape
from shapely.ops import linemerge, unary_union

K = 100000            # coordinates are whole numbers of 1/100000° (about 1 m), each point as its step from the last
FINE = 2.5            # m a line may be off by
KX, KY = 80420, 111130  # m per degree round Toronto
WEB = __file__.rsplit("/", 2)[0] + "/web/"

# the name on the radar → what runs there (s: streetcars, with the tracks only used for diversions; 1–6: that line; -: only drawn for a vehicle on it, being too small to find your way by), its names in the city's file
STREETS = {
    "Queen": ("s", "Queen St W", "Queen St E"), "King": ("s", "King St W", "King St E"), "Dundas": ("s", "Dundas St W", "Dundas St E"),
    "College": ("s", "College St"), "Carlton": ("s", "Carlton St"), "Gerrard": ("s", "Gerrard St E", "Gerrard St W"), "St Clair": ("s", "St Clair Ave W", "St Clair Ave E"),
    "Spadina": ("s1", "Lower Spadina Ave", "Spadina Ave", "Spadina Cres", "Spadina Rd"), "Bathurst": ("s", "Bathurst St"), "Queens Quay": ("s", "Queens Quay W", "Queens Quay E"),
    "Fleet": ("s-", "Fleet St"), "Lake Shore": ("s", "Lake Shore Blvd W", "Lake Shore Blvd E"), "The Queensway": ("s", "The Queensway"), "Roncesvalles": ("s", "Roncesvalles Ave"),
    "Howard Park": ("s-", "Howard Park Ave"), "Broadview": ("s", "Broadview Ave"), "Parliament": ("s", "Parliament St"), "Church": ("s", "Church St"), "Kingston Rd": ("s", "Kingston Rd"),
    "Coxwell": ("s", "Coxwell Ave"), "Main": ("s", "Main St"), "Cherry": ("s", "Cherry St"), "Sumach": ("s-", "Sumach St"), "Dufferin": ("s", "Dufferin St"), "Leslie": ("s", "Leslie St"),
    "Richmond": ("s", "Richmond St W", "Richmond St E"), "Adelaide": ("s", "Adelaide St W", "Adelaide St E"), "Wellington": ("s-", "Wellington St W", "Wellington St E"),
    "York": ("s-", "York St"), "Bay": ("s", "Bay St"), "Victoria": ("s-", "Victoria St"), "McCaul": ("s-", "McCaul St"), "Ossington": ("s", "Ossington Ave"), "Shaw": ("s-", "Shaw St"),
    "Lansdowne": ("s", "Lansdowne Ave"), "Manitoba": ("s-", "Manitoba Dr"),
    "Yonge": ("1", "Yonge St"), "University": ("1", "University Ave"), "Queen's Park": ("1", "Queen's Park", "Queen's Park Cres W"), "Allen": ("1", "William R Allen Rd", "William R Allen Rd S"), "Keele": ("1", "Keele St"),
    "Bloor": ("2", "Bloor St W", "Bloor St E", "Prince Edward Viaduct"), "Danforth": ("2", "Danforth Ave"), "Sheppard": ("4", "Sheppard Ave E", "Sheppard Ave W"),
    "Eglinton": ("5", "Eglinton Ave W", "Eglinton Ave E"), "Finch": ("6", "Finch Ave W", "Finch Ave E"),
}
# nothing runs on these; they're to find your way by: the city's major arterials, and streets everyone knows between them. Name on the radar, if it isn't the first of the names less its last word
for names in ("Front St W/Front St E", "Jarvis St", "Sherbourne St", "Wellesley St E/Wellesley St W", "Harbord St", "Davenport Rd", "Dupont St", "Avenue Rd=Avenue Rd", "Mount Pleasant Rd", "Bayview Ave", "Pape Ave", "Greenwood Ave",
              "Woodbine Ave", "Dovercourt Rd", "Christie St", "Eastern Ave", "Victoria Park Ave", "Don Mills Rd", "Lawrence Ave E/Lawrence Ave W", "Steeles Ave E/Steeles Ave W", "York Mills Rd", "Wilson Ave", "Islington Ave", "Kipling Ave",
              "Martin Grove Rd", "Royal York Rd", "Jane St", "Weston Rd=Weston Rd", "Black Creek Dr", "Dixon Rd", "Rexdale Blvd", "Albion Rd", "Hwy 27=Highway 27 N/Highway 27 S", "Burnhamthorpe Rd", "Browns Line=Brown's Line", "Evans Ave",
              "Parkside Dr", "Runnymede Rd", "Annette St", "Caledonia Rd", "Oakwood Ave", "Rogers Rd", "Vaughan Rd=Vaughan Rd", "Warden Ave", "Birchmount Rd", "Kennedy Rd", "Midland Ave", "Brimley Rd", "McCowan Rd", "Markham Rd", "Morningside Ave",
              "Ellesmere Rd", "Pharmacy Ave", "O'Connor Dr", "Danforth Rd=Danforth Rd", "Cosburn Ave", "Overlea Blvd", "McNicoll Ave"):
    label, _, own = names.rpartition("="); own = own.split("/"); STREETS[label or " ".join(w for w in own[0].split() if w not in ("E", "W")).rsplit(" ", 1)[0]] = ("", *own)
parts = lambda g: [x for x in getattr(g, "geoms", [g]) if x.geom_type == "LineString" and x.length > 0]
flat = lambda c: [((x + 79.38) * KX, (y - 43.65) * KY) for x, y, *_ in c]

def one(lines, wide):  # a divided road's two sides, up to wide m apart → one of them; then end to end across gaps
    out = []
    for l in sorted(parts(linemerge(lines)), key=lambda l: -l.length):
        rest = l.difference(unary_union([o.buffer(wide, cap_style="flat") for o in out])) if out else l
        out += [p for p in parts(rest) if p.length > (60 if rest is not l and not rest.equals(l) else 0)]
    ls = [list(l.coords) for l in sorted(out, key=lambda l: -l.length)]
    while True:
        best = min(((math.dist(a[ea], b[eb]), i, j, ea, eb) for i, a in enumerate(ls) for j, b in enumerate(ls) if i < j for ea in (0, -1) for eb in (0, -1)), default=(1e9,))
        if best[0] > 90: break
        _, i, j, ea, eb = best; b = ls.pop(j); a = ls[i]; ls[i] = (a if ea else a[::-1]) + (b[::-1] if eb else b)
    ls = sorted((LineString(l) for l in ls), key=lambda l: -l.length); kept = ls[:1]
    for l in ls[1:]:  # not scraps, a namesake across town, or the rest of a side already there
        if l.length > 450 and min(l.distance(k) for k in kept) < 1500 and l.difference(unary_union(kept).buffer(150)).length > 0.3 * l.length: kept.append(l)
    return kept

def main(src):
    csv.field_size_limit(1 << 30); by = {n: s for s, (_, *names) in STREETS.items() for n in names}; got = {}
    for r in csv.DictReader(open(src, encoding="utf-8-sig")):
        if r["LINEAR_NAME_FULL"] in by and r["FEATURE_CODE_DESC"] not in ("Laneway", "Trail", "Walkway", "Pending"):
            for l in parts(shape(json.loads(r["geometry"]))): got.setdefault(by[r["LINEAR_NAME_FULL"]], []).append(LineString(flat(l.coords)))
    out = []
    for name, (runs, *names) in STREETS.items():
        lines = [l.simplify(FINE if runs else 5) for l in one(got[name], 110 if name in ("Spadina", "Queen's Park") else 45)]; packed = []
        for l in lines:
            p, x0, y0 = [], 0, 0
            for x, y in l.coords:
                x, y = round((x / KX - 79.38) * K), round((y / KY + 43.65) * K)
                if not p or (x, y) != (x0, y0): p += [x - x0, y - y0]; x0, y0 = x, y
            packed.append(p)
        out.append([name, runs, *packed]); print(f"{name:14}{runs:3}{[round(l.length) for l in lines]} {sum(len(p) // 2 for p in packed)} points")
    text = json.dumps({"k": K, "streets": out}, ensure_ascii=False, separators=(",", ":")); open(WEB + "streets.js", "w").write("// Generated by tools/build_streets.py from the City of Toronto's centreline (Open Government Licence – Toronto). Do not edit by hand.\n// streets[i] = [name, what runs there (s: streetcars, 1–6: that line, or nothing; -: a side street), line, …]; a line is x, y in 1/k°, each point as its step from the last\nwindow.STREETS = " + text + ";\n")
    print(f"{len(out)} streets, {len(text) / 1024:.0f} KB, {len(gzip.compress(text.encode())) / 1024:.0f} KB compressed")

if __name__ == "__main__": main(sys.argv[1])
