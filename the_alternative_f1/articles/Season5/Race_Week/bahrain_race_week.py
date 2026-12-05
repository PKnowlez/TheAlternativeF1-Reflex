import reflex as rx
from the_alternative_f1.articles.components import zoomable_image, image_carousel

article = {
    "title": "Race Week: Bahrain",
    "blurb": "Regulations, Sprint Races, Championships On the Line, Oh My!",
    "content": [
        "The time between the podium celebration in Abu Dhabi to now has been anything but normal for the league. The Intern published one of their finest pieces of work this season, a portion of the league rioted against the FIA's announcement, and now a vote to ratify new regulations and methods for Sprint Races has come to a close. So before we get into evaluating the racing and history of the league in Bahrain, let's take a look at the results of the week's happenings.",

        "INSERT RESULTS OF POLLS",

        "With all this said, how has the league faired at Bahrain in previuos outtings? Twice, the desert circuit has hosted races for the league, both times as a season opener. During Season 1, Bahrain hosted the first ever league race. In this event, Nick took home his first ever win and the rest is history. Surprisingly, no other driver finished on the podium in that race due to regulations allowing AI to compete and take places.",

        "Fast forwarding through Seasons 2 & 3, the league next raced at Bahrain in Season 4. A tight fought battle with a late safety car and plenty of penalties lead to Patrick stealing a win off of Joshua at the line. Joshua, Nick, and Brently followed in close pursuit after all the penalty times were added up. This coming week will see Bahrain host its first ever Sprint. With the vote closed, drivers will <INSERT WHAT THE RESULT IS>. From there, the paddock will shift gears for the Feature Race where major points are up for grabs for both championships.",

        rx.vstack(
            zoomable_image(
                src="/thealternativef1-cloudflare/Season5/Race_Week/2027tracksakhirdetailed.jpg",
                width="100%",
                border_radius="md",
                box_shadow="0 4px 12px rgba(0,0,0,0.3)",
            ),
            align_items="center",
            width="100%",
            margin_y="4",
        ),

        "Bahrain provides a handful of incredible overtaking opportunities at the end of all four straight modes. Along with those on track moments, the circuit also provides a challenging off-track strategy decision with respect to tire degredation. Drivers who pace themselves may come out ahead on a one-stop versus drivers who push to the limit on a two-stop strategy. With the reverse grid start in play as well, these strategies may be competely irrelevant as the likelihood of a safety car increases during reverse grid races. ",

        rx.heading(
            "Rumor Mill Round Up",
            size="4",
            color="#00b4da",
            margin_top="6",
            margin_bottom="3",
            font_family="Outfit",
        ),

        "Still no official word on the return of Erick or Brently. But there have been rumblings of mini offseason leagues spinning up. From a 5-6 race NASCAR serires, LMU endurance racing, and even a dedicate F2 mini series. As official word comes out about each of these, we will be sure to release articles and details.",
    ],
    "image": "/thealternativef1-cloudflare/Season5/Race_Week/GettyImages-2180660107.jpg",
    "author": "Patrick",
    "date": "December 7, 2026",
    "season": 5,
    "fia": True,
}
