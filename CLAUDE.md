# Hello Azure: working rules

- Ask before creating, changing or deleting anything in Azure or in GitHub settings.
- Never commit keys, personal details or client material.
- Write the test before the code it checks.
- Work on a branch and open a pull request. Claude merges it once the tests pass on the latest commit. If they fail or have not finished, do not merge.
- Never deploy to Azure without a yes from Steve for that deployment. Show him the preview first.
- One board item per chat. The issue holds the context.
- Record the result and cost on the issue when an item is done.
- When something surprises us, add a line to LEARNINGS.md the same day.
- Before the repo goes public, check the files and Git history, then get Steve's OK.
- Keep explanations short and in plain English.

## Facts to know

- Tests need the app running at http://localhost:8080, or BASE_URL set to another address.
- Azure resource group: rg-hello-azure-dev, UK South.
- The deploy identity only has rights on that resource group, so the Microsoft.App provider must be registered by Steve's own account first.
- A new GitHub package is private. Make it public before the first deployment, or Azure cannot fetch it. This cannot be reversed.
