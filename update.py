name: Auto Update VPN Sub

on:
  schedule:
    - cron: '*/30 * * * *'
  workflow_dispatch:

permissions:
  contents: write

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Run updater
        run: python3 update.py
      - name: Commit and push
        run: |
          git config --global user.name "VPN Bot"
          git config --global user.email "bot@users.noreply.github.com"
          git add sub.txt
          git commit -m "Update working servers" || exit 0
          git push
