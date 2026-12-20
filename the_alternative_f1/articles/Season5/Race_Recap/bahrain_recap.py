import reflex as rx
from the_alternative_f1.articles.components import zoomable_image, image_carousel

article = {
    "title": "Racing so Dry the Desert Looked Moist",
    "blurb": "Jaden wins, but at what cost. The sleepiest race of the season? Some are even saying, lower ratings than the Doomsday premier on Rotten Tomatoes. Yikes...",
    "content": [
        "So let's get things straight. That was kinda mid racing. Maybe if Eddie and Evelo would show up the heat would turn up and we'd see some true racing. But instead we just watched Jairo and Jaden run away with things...it's like Season 4 all over again. Honestly, that Jaden win is late in the season. Slacking? Probably.",

        rx.box(
            zoomable_image(
                src="/thealternativef1-cloudflare/Season4/Images/Mexico Missing.png",
                float="right",
                width="238px",
                margin_left="16px",
                margin_bottom="8px",
                margin_top="8px",
                border_radius="md",
                box_shadow="0 4px 12px rgba(0,0,0,0.3)",
            ),
            rx.text(
                "Ok, so yeah it was a bit ass. And yeah, maybe there were some exploits. And yeah maybe the maFIA is being weird. And yeah I do miss Eddie. ",
                rx.text("Wait wtf.", as_="em"),
                " Did I just say that? Ruh roh. A race with no Taveras really is a disappointing day tbh. So Imma try and salvage that miserable excuse for a race with some memes.",
                color="#E0E0E0",
                font_size="md",
                line_height="1.7",
            ),
            width="100%",
            margin_bottom="4",
        ),

        rx.heading(
            "MEMES - Sprint Shit",
            size="4",
            color="#00b4da",
            margin_top="6",
            margin_bottom="3",
            font_family="Outfit",
        ),

        rx.grid(

            columns="2",
            spacing="3",
            width="100%",
            margin_y="4",
        ),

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
                rx.text(
                    "Upon review of the Sprint Race in Bahrain, league officials have noted two potential lapses in racing integrity from the league.",
                    color="black",
                    font_size="md",
                    line_height="1.6",
                ),
                rx.text(
                    "First, upon surveying the entire field, numerous off track exploits occurred. Due to the number of exploits that occurred, any possible ruling would likely shuffle the league nearly back into the same order. Therefore, this announcement serves as a league wide warning. If off track exploits are used to avoid penalties and gain meaningful and lasting advantages on cars behind in future races, more severe verdicts will be provided to offending drivers.",
                    color="black",
                    font_size="md",
                    line_height="1.6",
                ),
                rx.text(
                    "Second, upon review of the pit timing of each driver within the Sprint Race, one stands out as an outlier. One driver chose to pit near and around Lap 4 of the Sprint Race for soft tires. Inevitably, this driver's pace suffered tremendously near the end of the race, dropping them down the final finishing order. Due to this being the first F2 car utilization in league history, this has been assumed as a mistake. Going forward, if any driver uses this form of strategy to exploit the reverse grid Feature Race, league officials will rectify the scenario prior to the start of the Feature Race.",
                    color="black",
                    font_size="md",
                    line_height="1.6",
                ),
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
