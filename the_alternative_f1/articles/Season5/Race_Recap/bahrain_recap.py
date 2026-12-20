import reflex as rx
from the_alternative_f1.articles.components import zoomable_image, image_carousel

article = {
    "title": "Desert Dry Racing",
    "blurb": "Jaden wins, but at what cost. The sleepiest race of the season? Some are even saying, lower ratings than the Doomsday premier on Rotten Tomatoes. Yikes...",
    "content": [
        "So let's get things straight. That was kinda mid racing. Maybe if Eddie and Evelo would show up the heat would turn up and we'd see some true racing. But instead we just watched Jairo and Jaden run away with things...it's like Season 4 all over again. Honestly, that Jaden win is late in the season. Slacking? Probably.",

        rx.box(
            rx.vstack(
                rx.heading(
                    "Official Notice",
                    font_size="xl",
                    font_weight="bold",
                    color="black",
                    flex="1",
                ),
                rx.text(
                    "For Immediate Release\nOfficial FIA Communication\n2026 Bahrain GP - Official Sprint Race League Wide Warning",
                    color="#555555",
                    font_size="md",
                    line_height="1.6",
                    white_space="pre-line",
                ),
                rx.divider(border_color="#363635", margin_y="3", width="100%"),
                rx.divider(border_color="#363635", margin_y="3", width="100%"),
                rx.text(
                    "THE ALTERNATIVE F1 LEAGUE",
                    color="black",
                    font_weight="bold",
                    font_size="md",
                    line_height="0.5",
                ),
                rx.text(
                    "Where racing meets integrity and fair competition.",
                    color="#555555",
                    font_style="italic",
                    font_size="md",
                    line_height="0.5",
                ),
                spacing="3",
                align_items="start",
                width="100%",
            ),
            bg="white",
            padding="20px",
            border_radius="4px",
            border="1px solid #E0E0E0",
            border_left="4px solid #00b4da",
            font_family="sans-serif",
            margin_y="6",
            width="100%",
        ),
    ],
    "image": "/thealternativef1-cloudflare/Season5/Race_Recap/Bahrain/bahrain_cover.png",
    "author": "The Intern",
    "date": "December 19, 2026",
    "season": 5,
    "fia": True,
}
