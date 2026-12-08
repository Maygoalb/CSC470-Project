HOW TO START THIS PROJECT AS A GROUP MEMEMEBR:

````markdown
# Unreal Engine 5.8 Team Setup

Everyone on the team must use the **same version (5.8)**.

## 1. Check your computer

- 16 GB RAM or more
- 50 GB or more free disk space

## 2. Install the Epic Games Launcher

1. Go to **unrealengine.com** and click **Download**. Which installs the launcher.
2. Install it and sign in. Make a free Epic account if you do not have one.

## 3. Install Unreal Engine 5.8
Then on the launcher:
1. Click the **Develop** tab at the top.
2. Serach for and Open **Unreal Engine 5.8**.
3. Click the **gear icon** next to Install. Turn off Android, iOS, and Linux. Keep Windows. Or keep the version for your device OS.
4. Click **Install**.
5. . It is a large download, so it takes time.

## 4. Install Git (you should probabaly already have this) and Git LFS 

1. Open PowerShell (doesnt matter what directory) and run this once: `git lfs install`

## 5. Get the project

1. Accept the GitHub invite (if you have not recived one notify Maygoal).
2. Clone the repo to your computer.
3. Double-click the `.uproject` file. If it asks which version, pick 5.8.
4. The first open compiles shaders, so wait several minutes.



## 7. Team rules

- Pull before you start working. Commit small and often.
- Only one person edits a level or Blueprint at a time. Tell the team in chat first.
- Do not upload these file to the git(prevent that by adding it to the gitignore): `Binaries`, `Intermediate`, `Saved`, `DerivedDataCache`, `.vs`.
- Do upload (basically the unreal engine files): `Content`, `Config`, `Source`, and the `.uproject` file.
````