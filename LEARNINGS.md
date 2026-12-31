# Learnings

What surprised us, and what the kickoff skill should do about it.

| Date | What happened | Change to the skill |
| --- | --- | --- |
| 30 Dec 2026 | Three docs and four or more stages were too much for a one-page app | Add a small size: one doc, two or three stages |
| 30 Dec 2026 | The cloud chat could build and test .NET, but could not pull images or reach Azure | Check what the session can do before planning |
| 30 Dec 2026 | One set of browser tests can check the PC, GitHub and the live site | Make the test address a setting |
| 30 Dec 2026 | The first deployment has hidden prerequisites: a public image and a registered provider | List first-deployment prerequisites as board checks |
| 30 Dec 2026 | A cloud chat may not write GitHub workflow files to the PC, as they are protected | Hand workflow files to the user to add themselves |
| 30 Dec 2026 | A new PC had no Git name or email, and GitHub CLI could not manage boards | Check both at the start, and use GitHub's no-reply email |
| 30 Dec 2026 | Pushing the workflows straight to main would have published the image too early | Put only the notes on main first, then add the app by pull request |
| 31 Dec 2026 | The GitHub repo was public, though the plan said private. A check of files and history found nothing private, so it stays public | Set the visibility when creating the repo, then confirm it |
| 31 Dec 2026 | The first image publish was refused with "denied", though the permissions were right. A rerun worked | Rerun a failed publish once before changing any settings |
| 31 Dec 2026 | This repo is public, so its run logs are too, and GitHub variables show in them. The Azure IDs are not passwords, but we saved them as secrets so logs hide them | On a public repo, save the Azure IDs as environment secrets |
| 31 Dec 2026 | GitHub now puts ID numbers in the name it gives Azure (`owner@id/repo@id`) for new repos, so the older format in many guides would not match | Read the exact format from GitHub before creating the federated credential |
| 31 Dec 2026 | The second preview showed "Delete" lines for settings Azure had filled in itself. The app was not deleted, and only one setting changed, from its default to blank | Explain that these lines are usually defaults, and compare the settings before and after deploying |
