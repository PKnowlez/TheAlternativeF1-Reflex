import reflex as rx
from the_alternative_f1.articles.components import zoomable_image, image_carousel

article = {
    "title": "Race Week: COTA",
    "blurb": "The league returns to Texas for the first time since The Incident. Will the Red Bull duo out perform the new look McLaren team? Will crash ours ensue? Only time will tell.",
    "content": [
        "Huge disgrace, no article this week. Apologies to the loyal readers. To those who don't read usually, well you'll never know.",

        rx.vstack(
            zoomable_image(
                src="/thealternativef1-cloudflare/Season5/Race_Week/44584.png",
                width="100%",
                border_radius="md",
                box_shadow="0 4px 12px rgba(0,0,0,0.3)",
            ),
            align_items="center",
            width="100%",
            margin_y="4",
        ),
    ],
    "image": "/thealternativef1-cloudflare/Season5/Race_Week/44540.avif",
    "author": "Patrick",
    "date": "December 30, 2026",
    "season": 5,
}
