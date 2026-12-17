# Git Workflow for Our Team

Follow these steps for every task. The main branch is `master`.


## Step 1: Pick an issue

1. Open the **Issues** tab on GitHub.
2. Pick an issue that nobody has taken.
3. Assign it to yourself. Remember the issue number.

## Step 2: Make a branch from master

1. Close Unreal Engine.
2. Update your copy of master:
   ```
   git checkout master
   git pull
   ```
3. Make your new branch:
   ```
   git checkout -b name_of_new_branch
   ```

## Step 3: Do the work

1. Open the project in Unreal and do your task.
2. Save everything: **Ctrl + Shift + S**.
3. Close Unreal before you commit.

## Step 4: Commit and push

1. Check what changed:
   ```
   git status
   ```
2. Add only your files and commit:
   ```
   git add .
   git commit -m "your commit message"
   ```
3. Push your branch:
   ```
   git push -u origin name_of_your_new_branch
   ```

## Step 5: Open a pull request and attach the issue

1. Go to the repo on GitHub. Click **Compare & pull request**.
2. Set **base** to `master` and **compare** to your branch.
3. Write a short title (example: `Add house Blueprint`).
4. In the description, write this line to attach the issue:
    write what oissue this is addressing . 
   ```
   Closes #12
   ```
   - GitHub links the issue to the pull request.
   - When the pull request is merged, the issue closes by itself, without you doing anything.
5. Also write 2 or 3 lines: what you did, and how to test it.
6. Optional: on the right side, open **Development** and link the issue there too.
7. Click **Create pull request**.

## Step 6: Review and merge

1. Ask one teammate to review. Post the link in Discord.
2. Fix any comments. Push again to the same branch. The pull request updates by itself.
3. After the review is approved, click **Merge pull request**.


## Step 7: Clean up
go back to master and pull the updates on master into your local version of master.
```
git checkout master
git pull
```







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