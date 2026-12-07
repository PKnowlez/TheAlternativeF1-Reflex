import reflex as rx
from the_alternative_f1.articles.components import zoomable_image, image_carousel

article = {
    "title": "Race Week: Bahrain",
    "blurb": "Regulations, Sprint Races, and Championships On the Line, Oh My!",
    "content": [
        "The time between the podium celebration in Abu Dhabi and now has been anything but normal for the league. The Intern published one of their finest pieces of work this season, a portion of the league rioted against the FIA's announcement, and now a vote to ratify new regulations and methods for Sprint Races has come to a close. So before we get into evaluating the racing history of the league in Bahrain, let's take a look at the results of the week's official proceedings.",

        rx.box(
            rx.vstack(
                rx.heading(
                    "Sprint Format Decision",
                    font_size="xl",
                    font_weight="bold",
                    color="black",
                    flex="1",
                ),
                rx.text(
                    "For Immediate Release\nOfficial FIA Communication",
                    color="#555555",
                    font_size="md",
                    line_height="1.6",
                    white_space="pre-line",
                ),
                rx.divider(border_color="#363635", margin_y="3", width="100%"),
                rx.text(
                    "Upon completion of official voting, the league has determined the following:",
                    color="black",
                    font_size="md",
                    line_height="1.6",
                ),
                rx.text(
                    rx.text("Initial Vote:", as_="span", font_weight="bold"),
                    "F2 cars will be used for Sprint Races.",
                    color="black",
                    font_size="md",
                    line_height="1.6",
                ),
                rx.text(
                    rx.text("Secondary Vote:", as_="span", font_weight="bold"),
                    "Settings for F2 cars will be:",
                    color="black",
                    font_size="md",
                    line_height="1.6",
                ),
                rx.unordered_list(
                    rx.list_item("Equal Performance and Fixed Setups"),
                    rx.list_item("Short Qualifying (single session)"),
                    rx.list_item("Standard Feature Race"),
                    rx.list_item("Long Duration"),
                    list_style_type="disc",
                    color="black",
                    font_size="md",
                    line_height="1.6",
                    padding_left="16px",
                    margin_bottom="2",
                ),
                rx.text(
                    "Upon agreement with dissenting drivers, forced cockpit view has been removed from the settings.",
                    color="black",
                    font_size="md",
                    line_height="1.6",
                ),
                rx.text(
                    "These changes go into effect in Bahrain on December 16th, 2026.",
                    color="black",
                    font_size="md",
                    line_height="1.6",
                ),
                rx.text(
                    "Both the F2 format and settings will be re-evaluated after the Bahrain GP to confirm no major issues occurred.",
                    color="black",
                    font_size="md",
                    line_height="1.6",
                ),
                rx.text(
                    "Finally, the Bahrain GP and Sprint will be moved from Wednesday 12/9 to Wednesday 12/16 to allow for adjustments to the regulations and to avoid conflicts with a number of teams and drivers.",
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

        "With all this said, how has the league faired at Bahrain in previuos outtings? Twice, the desert circuit has hosted races for the league, both times as a season opener. During Season 1, Bahrain hosted the first ever league race. In this event, Nick took home his first ever win and the rest is history. Surprisingly, no other driver finished on the podium in that race due to regulations allowing AI to compete and take places.",

        "Fast forwarding through Seasons 2 & 3, the league next raced at Bahrain in Season 4. A tight fought battle with a late safety car and plenty of penalties lead to Patrick stealing a win off of Joshua at the line. Joshua, Nick, and Brently followed in close pursuit after all the penalty times were added up. This coming week will see Bahrain host its first ever Sprint. With the vote closed, drivers will take their first official laps in F2 cars and race for both points and starting position. From there, the paddock will shift gears for the Feature Race where major points are up for grabs for both championships.",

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

        "Bahrain provides a handful of incredible overtaking opportunities at the end of all four straight modes. Along with those on track moments, the circuit also provides a challenging off-track strategy decision with respect to tire degredation. Drivers who pace themselves may come out ahead on a one-stop versus drivers who push to the limit on a two-stop strategy. With the reverse grid start in play as well, these strategies might be completely irrelevant as the likelihood of a safety car increases during reverse grid races. Regardless of strategy decisions and recent results, every single constructor is technically still in contention. While teams like Williams and Audi need true miracles, many others are still firmly in the proverbial driver seat to secure a championship or final standings podium finish.",

        rx.heading(
            "Rumor Mill Round Up",
            size="4",
            color="#00b4da",
            margin_top="6",
            margin_bottom="3",
            font_family="Outfit",
        ),

        "Still no official word on the return of Erick or Brently. However, some league pundits did notice Erick react to confirmation of the change of date for the Bahrain GP. Is this a potential signal that he is nearing a return? There have also been rumblings of mini offseason leagues spinning up. Including series such as a 5 or 6 race NASCAR series, LMU endurance racing, and even a dedicate F2 mini series. As official word comes out about each of these, we will be sure to release articles and details.",
    ],
    "image": "/thealternativef1-cloudflare/Season5/Race_Week/GettyImages-2180660107.jpg",
    "author": "Patrick",
    "date": "December 7, 2026",
    "season": 5,
    "fia": True,
}
