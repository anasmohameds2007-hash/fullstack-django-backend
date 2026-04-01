from django.http import HttpResponse, JsonResponse


def root(request):
    """Backend has no storefront; explain when someone opens http://localhost:8000/"""
    html = """<!DOCTYPE html>
<html lang="en">
<head><meta charset="utf-8"/><title>E-commerce API</title></head>
<body style="font-family:system-ui,sans-serif;max-width:42rem;margin:2rem auto;line-height:1.5">
<h1>E-commerce API (Django)</h1>
<p>This URL is the <strong>API server</strong>, not the shop website.</p>
<ul>
  <li><a href="/api/">API overview (JSON)</a></li>
  <li><a href="/admin/">Django admin</a></li>
</ul>
<p><strong>Shop UI:</strong> run <code>npm start</code> in the frontend project and open <a href="http://localhost:3000">http://localhost:3000</a></p>
</body>
</html>"""
    return HttpResponse(html)


def api_root(request):
    return JsonResponse(
        {
            "service": "ecommerce_api",
            "endpoints": {
                "auth_users": "/api/auth/users/",
                "products": "/api/products/products/",
                "categories": "/api/products/categories/",
                "cart": "/api/cart/",
                "admin": "/admin/",
            },
            "hint": "Full paths include trailing slashes where required (e.g. /api/products/products/).",
        }
    )
