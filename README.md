# davidpearlux.com

Cloudflare publishes the `site` folder on every push to `main`. There is no build step on Cloudflare.

## Edit the site
Change files in `source/`, then run `python3 source/build.py` and commit `source/` and `site/` together.

## Add a photo album
Export one Lightroom folder per place, named `Place_Country` (for example `Marrakesh_Morocco`), and zip it. Then run:

    python3 source/add_album.py Marrakesh_Prints.zip

Options: `--name`, `--country`, `--year`, `--cover IMG_0446`. Albums live in `source/albums.json` and photos in `source/photos.json`. Metadata, including GPS location, is removed from the web copies.
