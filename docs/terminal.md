## commands needed to do everything from the terminal 


1. **navigate to music folder**

2. **download tracks using spotify or ytdlp**
    a. `spotdl download` (get rid of everything after `?si`)
    b. `yt-dlp -x --audio-format mp3 --audio-quality 320K` (get rid of everything after `?si`)
3. **navigate to tuneup folder**
4. **start venv**
    a. `source /${your_path_to_tuneup}/.venv/bin/activate`
5. **upload songs to cloudflare via api using upload.py script**
    a. `python upload.py <folder>` 
        i. folder is the folder that you placed the mp3 files in during step 1
        ii. use full path it gets stupid if you don't
6. **run library.py to reindex**
    a. `python3 library.py`
7. **bump cache in static/sw.js**
    a. `nano static/sw.js`
8. **add changes to github and commit with message**
    a. `git add .`
    b. `git commit -m "bs message"`
    c. `git push`
