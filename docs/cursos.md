# Download Media

> How to download videos from X, Instagram and YouTube and the lessons of courses you have access to, to watch offline

On course pages from Hotmart, Circle, Upward Academy and Altra Labs, and on YouTube playlists, the **Download Media** button appears in the top bar. It reads the modules and lessons with the current profile's login.

## A Single Video

Hover over a video that can be downloaded, in an X or Instagram post, a reel, the YouTube player or a plain video on any site, and the **Download Video** button appears in its top corner. Clicking it sends the video to the **Downloads** list, with the profile's login, without opening any dialog. On an open post, a reel or a YouTube video, the top bar button does the same.

The video goes to the videos folder named "Title [id]".

## Choose the Lessons

In the dialog, check the modules or lessons you want. **Download** sends them to the **Downloads** list, one at a time, into the profile's download folder, as Course › Module › Lesson.

A lesson locked for your account shows a lock and is left out.

## Names, Description and Materials

In **Folder and File Names**, each slash is a folder and the last part is the video name. **Insert** adds the course, module, lesson, their numbers or the site, and the line below shows where the first checked lesson will go.

With **Description and Materials** checked, the lesson description becomes an HTML page next to the video, and the lesson files go into the "Lesson - Materiais" folder.

## What Savanna Needs

Downloads use yt-dlp, with ffmpeg to join audio and video. Both run only while a lesson downloads. Without them, the dialog shows the Homebrew command to install them.

## Pause and Resume

In the Downloads list, each lesson has pause, resume and cancel. When you quit Savanna, what was downloading is paused and resumes where it stopped. A lesson already in the folder is not downloaded again.

## Personal Use

Download only what you have access to, for personal use. Video protected by DRM (Widevine, FairPlay or PlayReady) is not downloaded: the lesson shows the shield and "Protected, not available for download", and Savanna does not try again.

To turn it off, go to **Settings › Features** and turn off **Download Media**.
