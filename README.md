# Hello Azure

A one-page .NET 10 app on Azure Container Apps. It says "Hello world". **Press me** changes the text to a random colour.

## Run it on your PC

Needs the .NET 10 SDK and Python.

```
dotnet run --project src --urls http://localhost:8080
```

Open http://localhost:8080. To run the tests, leave the app running and use a second terminal:

```
pip install -r tests/requirements.txt
playwright install chromium
pytest tests
```

## What is where

| Folder | What it holds |
| --- | --- |
| `src` | The app |
| `tests` | Browser tests, used on a PC, in GitHub and on the live site |
| `infra` | The Azure setup, as Bicep |
| `.github/workflows` | Test and publish on merge; deploy when started by hand |

## Remove it from Azure

This deletes the app and everything in its resource group:

```
az group delete --name rg-hello-azure-dev
```

The Entra app that GitHub signs in with sits outside the group. Delete that too.
