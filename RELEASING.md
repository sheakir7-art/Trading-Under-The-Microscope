# Releasing AScalper

1. Stage only the two explicitly approved educational source packages and their documentation. Review archive contents for private strategies, credentials, account information and proprietary data.
2. Record the SHA-256 of each candidate ZIP. Test those exact files. For NinjaTrader, verify clean installation, compilation, strategy selection and a short simulation or Playback run. For TradingView, verify Pine compilation, chart application and a short Strategy Tester run. Record the platform version, settings, dates, observed orders and limitations.
3. Keep the release in draft until both packages meet the required checks. Use title **AScalper v1.0** and tag `ascalper-v1.0.0`. Use a new tag for each update so older links and counts remain attributable to their version.
4. Attach one ZIP per platform. Each ZIP should contain editable source, installation and input instructions, platform limitations and an educational risk disclaimer.
5. Publish, then retrieve each asset's `browser_download_url` from GitHub. Download both while signed out, confirm their SHA-256 hashes, and use those verified URLs in the YouTube description.
