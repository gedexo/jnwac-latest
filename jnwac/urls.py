from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

urlpatterns = (
    [
        path("admin/", admin.site.urls),
        path("", include("web.urls", namespace="web")),
        path(
            "ckeditor5/",
            include("django_ckeditor_5.urls"),
            name="ck_editor_5_upload_file",
        ),
    ]
    + static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
)

admin.site.site_header = "Jamia Nadwiyya Women's College Administration"
admin.site.site_title = " Jamia Nadwiyya Women's College Admin Portal"
admin.site.index_title = "Welcome to Jamia Nadwiyya Women's College Admin Portal"
