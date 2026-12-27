#!/usr/bin/env node
// Builds the site that GitHub Pages serves (and the iPhone app loads): copies web/ to _site/, stamps the build
// (commit · date) into the page and puts the rail and street data (rail-lines.js, streets.js, tracks.js) inside it, so the page is one request.
const fs = require("fs"), path = require("path"), { execSync } = require("child_process");
const root = path.join(__dirname, ".."), src = path.join(root, "web"), out = path.join(root, "_site");
let sha = process.env.GITHUB_SHA || "";
if (!sha) { try { sha = execSync("git rev-parse HEAD", { cwd: root }).toString().trim(); } catch { sha = "dev"; } }
sha = sha.slice(0, 7);
const date = new Date().toLocaleDateString("en-CA", { timeZone: "America/Toronto" });

fs.rmSync(out, { recursive: true, force: true });
fs.cpSync(src, out, { recursive: true });
const file = path.join(out, "index.html");
let built = fs.readFileSync(file, "utf8").replace(/<meta name="build" content="[^"]*">/, `<meta name="build" content="${sha} · ${date}">`);
if (!built.includes(`content="${sha} · `)) throw new Error("build marker not found in web/index.html");
for (const name of ["rail-lines.js", "streets.js", "tracks.js"]) {
  const tag = `<script src="${name}"></script>`, data = fs.readFileSync(path.join(out, name), "utf8").replace(/^\/\/.*\n/gm, "").trim();
  if (!built.includes(tag) || data.includes("</script")) throw new Error(`${name} can't go into web/index.html`);
  built = built.replace(tag, () => `<script>${data}</script>`);
  fs.rmSync(path.join(out, name));
}
fs.writeFileSync(file, built);
// the site briefly lived at /web/; send old bookmarks and Home Screen icons to the root
fs.mkdirSync(path.join(out, "web"));
fs.writeFileSync(path.join(out, "web", "index.html"), `<!doctype html><meta charset="utf-8"><title>Where's my friggin' streetcar</title>
<script>location.replace("../" + location.search + location.hash)</script><a href="../">Where's my friggin' streetcar</a>\n`);
console.log(`_site/ built: ${fs.readdirSync(out).join(", ")} (build ${sha} · ${date})`);
