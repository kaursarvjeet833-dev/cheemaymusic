# Cheema Y

This static music site includes local MP3 playback, song search, the Instagram QR code, and the latest uploads from the official Cheema Y YouTube channel.

## Publish with GitHub Pages

1. Upload the contents of this folder, including the MP3 files and the hidden `.github` folder, to a public GitHub repository.
2. In the repository, open **Settings → Pages** and choose **GitHub Actions** as the build and deployment source.
3. The workflow publishes the site on pushes to `main` or `master`. It also checks the official YouTube channel feed once a day and publishes the latest videos using YouTube's embedded player. It does not download or copy YouTube audio.

The MP3 files must remain alongside `index.html`. The site and its MP3s will be publicly accessible when published.
