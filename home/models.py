from django.db import models

from wagtail.admin.panels import FieldPanel
from wagtail.fields import StreamField
from wagtail.models import Page

from . import blocks as custom_blocks


class HomePage(Page):
    # Our StreamField where we can add multiple blocks
    body = StreamField(
        [
            ("faq", custom_blocks.FAQBlock()),
            ("testimonial", custom_blocks.TestimonialBlock()),
            ("cta", custom_blocks.CTABlock()),
        ],
        use_json_field=True,
        blank=True,
    )

    content_panels = Page.content_panels + [
        FieldPanel("body"),
    ]