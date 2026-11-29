# davidhose.com

The portfolio site of David Hose, visual designer and illustrator. It is a plain static site, hosted on Cloudflare.

## How it's organized

| Folder | What's in it |
| --- | --- |
| `site/` | The website exactly as visitors see it. Cloudflare publishes this folder. |
| `site/images/<project>/` | The images for each project, numbered in the order they appear. |
| `site/css/style.css` | All colors, fonts and spacing. The settings at the top change the whole site. |
| `tools/content.json` | Every project's title, description, captions and image list. |
| `tools/build.py` | Rebuilds every page in `site/` from `content.json`. |

## Making updates

You don't need to edit code. Ask Claude something like "add a new project called X with these images and this description", or "change the caption on the third Emoji image". Claude updates `content.json`, runs `python3 tools/build.py`, and pushes the change. Cloudflare publishes it within a minute or two.

If you edit anything by hand, edit `content.json` (or `site/css/style.css` for styling) rather than the HTML pages, because `build.py` rewrites the HTML pages each time it runs. The About page text lives in `tools/build.py`.

## Cloudflare settings

The site runs on Cloudflare Workers (static assets). `wrangler.jsonc` tells Cloudflare to publish the `site/` folder. Every push to `main` deploys automatically.

## Old links

Page addresses match the old Squarespace site, so existing links keep working. `site/_redirects` sends `/fun` to `/personal/` and the old resume link to `/David_Hose_Resume.pdf`.
