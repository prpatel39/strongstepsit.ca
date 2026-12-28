# Strong Steps IT website (static, GitHub Pages)

Upload every file in this folder to the root of your repository, then enable
**Settings > Pages > Deploy from a branch > main / root** and set the custom domain to `strongstepsit.ca`.

DNS: four A records for `@` (185.199.108.153, .109.153, .110.153, .111.153) and a CNAME for `www`
pointing to `YOUR-USERNAME.github.io`. Keep your MX records.

## Before launch
- `site.js`: add your booking link (the online booking button stays hidden until you do).
- Confirm the email `info@strongstepsit.ca`.
- Check the industries, plan contents and FAQ answers: they are suggested drafts.
- Replace "Custom quote" in the pricing page if you want to publish prices.
- Add your phone number, address and a privacy policy.

`build.py` regenerates the HTML pages (`python3 build.py`) if you change shared parts such as the menu.
