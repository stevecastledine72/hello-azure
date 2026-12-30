# Build with the full SDK, then ship only the small runtime image.
FROM mcr.microsoft.com/dotnet/sdk:10.0 AS build
WORKDIR /src
COPY src/ .
RUN dotnet publish -c Release -o /app

FROM mcr.microsoft.com/dotnet/aspnet:10.0
WORKDIR /app
COPY --from=build /app .
# Run as the ordinary user built into the image, not as root.
USER $APP_UID
EXPOSE 8080
ENTRYPOINT ["dotnet", "HelloAzure.dll"]
