import reflex as rx
from the_alternative_f1.articles.components import zoomable_image, image_carousel

article = {
    "title": "What are the odds?",
    "blurb": "So you think you've got a chance to win it all? In a season unlike any other, technically you just might.",
    "content": [
        "Historically tied to the same number of unique winners as Season 4, however in S4 it took 10 feature races and this season it only took 7. In other seasons, they have gotten to their maximum number of unique feature race winners in as little as 8 feature races (S2 and S3). Season 1 took 15 feature races.\n\nWith sprints included Season 5 has the most unique race winners with 6 different drivers winning races.",

        "After 8 races the top 4 teams are spread over 71.5 points\nSeason 4 104\nSeason 3 67\nSeason 2 42\nSeason 1 230\n\nWhole field spread by 234.5\nS4 194\nS3 149\nS2 208\nS1 269\n\n327 points left for a team to score (1-2 all races and sprints + 24 bonus points)",

        "Down to through Mercedes, because if a team 1-2s all the races and sprints and scores the 24 bonus points they will outscore a 3-4 finish which is only 195 points, giving a spread of 132 points",

        rx.heading(
            "Front Runners",
            size="4",
            color="#00b4da",
            margin_top="6",
            margin_bottom="3",
            font_family="Outfit",
        ),

        "If Ferrari 1-2s out, they will win, no matter what Cadillac does, including if Cadillac scores all the bonus points\n\nMore likely path, outscoring Cadillac by 6 points per race and by 1 point in the sprints. This is essentially placing 1st and 5th each race with one bonus point while Cadillac places 2nd and 4th with no bonus points.\n",

        "The task is taller for McLaren but similarly doable by outscoring Cadillac by 11 points per race.\n\nIn this scenario Cadillac would need to average 2nd and 5th while McLaren would need to average 1st and 4th",

        "For Red Bull the task might not be possible based on previous driver records and current streakiness. However, to make it happen, the duo needs to score 12 points more than Cadillac per race. Realistically to do this, they must average 1st and at least 2 points from their second driver with Cadillac averaging 3rd place and a DNF per race.",

        rx.heading(
            "Midfield",
            size="4",
            color="#00b4da",
            margin_top="6",
            margin_bottom="3",
            font_family="Outfit",
        ),

        "For Mercedes, we are teetering on the requirement of a double DNF for Cadillac per race to work. The requirement is outscoring by 21 points per race and a point per sprint.",

        "Haas is in a similar boat, needing to outscore Cadillac by 29 points per race. This, in the most opportunistic scenarios might be a task too tall this season. But still mathematically possible, even if the Cadillac duo finishes races low in the standings each week.",

        rx.heading(
            "Back Markers",
            size="4",
            color="#00b4da",
            margin_top="6",
            margin_bottom="3",
            font_family="Outfit",
        ),

        "Outscoring Cadillac by 38.5 points per race will allow Audi to overcome the deficit. However, this is more points than any team has scored in a single race all season with both Cadillac (Australia) and McLaren (Suzuka) scoring 37 points as a team.",

        "For our last place constructor, Williams, the odds are nearly impossible. The math is still on their side but they need full league DNFs and double podiums, which means days where both drivers show up and race.",

        rx.heading(
            "Cadillac",
            size="4",
            color="#00b4da",
            margin_top="6",
            margin_bottom="3",
            font_family="Outfit",
        ),

        "Finally, Cadillac, our current leaders, simply can allow their opponents to outscore them, on average, by the following:",

        rx.unordered_list(
            rx.list_item("Ferrari: 5.32/race & 1.70/sprint", margin_bottom="2"),
            rx.list_item("McLaren: 9.34/race & 2.98/sprint", margin_bottom="2"),
            rx.list_item("Red Bull: 10.28/race & 3.28/sprint", margin_bottom="2"),
            rx.list_item("Mercedes: 18.40/race & 5.87/sprint", margin_bottom="2"),
            rx.list_item("Haas: 25.08/race & 8.00/sprint", margin_bottom="2"),
            rx.list_item("Audi: 33.13/race & 10.57/sprint", margin_bottom="2"),
            rx.list_item("Williams: 33.70/race & 10.76/sprint", margin_bottom="2"),
            list_style_type="disc",
            color="#E0E0E0",
            font_size="md",
            line_height="1.7",
            padding_left="24px",
            margin_bottom="4",
        ),
    ],
    "image": "",
    "author": "A Joint Patrick & The Intern Production",
    "date": "November 25, 2026",
    "season": 5,
}
