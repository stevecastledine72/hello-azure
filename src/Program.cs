var app = WebApplication.CreateBuilder(args).Build();

// Only run scripts and styles that come from this site.
app.Use(async (context, next) =>
{
    context.Response.Headers.ContentSecurityPolicy = "default-src 'self'";
    context.Response.Headers.XContentTypeOptions = "nosniff";
    await next();
});

app.UseDefaultFiles();   // "/" serves wwwroot/index.html
app.UseStaticFiles();

// Azure calls this to check the app is alive.
app.MapGet("/health", () => "ok");

app.Run();
