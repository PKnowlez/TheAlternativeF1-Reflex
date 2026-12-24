import reflex as rx
from the_alternative_f1.articles.components import zoomable_image, image_carousel

article = {
    "title": "'Twas the Week Without a Race",
    "blurb": "One last standings update, alongside league wide statistics and analysis. Who will come out on top in the new year and what rumors might become reality?",
    "content": [
        "Four races and two sprints to go. Has Joshua sold completely? Can he defend his title? Are Ferrari heating up just at the right time to take home the crown? What about Nick, Jairo, and Jaden? Can they contend? Does the mighty McLaren squad, a preseason favorite, have a chance to take a position or maybe two before the season ends? We will dive into each of these topics as well as a handful of new spicy rumors.",

        rx.heading(
            "How Does Season 5 Stack Up?",
            size="4",
            color="#00b4da",
            margin_top="6",
            margin_bottom="3",
            font_family="Outfit",
        ),

        "So far, Season 5 has been intriguing for a number of reasons. Most of those reasons are centered around one crucial aspect, the battery. The league has been challenged to find time to practice both circuits and strategies. With many drivers voting for the utilization of F2 cars in sprints to simply avoid the battery altogether. But if we take a look at the macro level, we'll see that Season 5 has some similarities to other seasons and a few potentially groundbreaking statistics that are unique to only this season.",

        rx.box(
            zoomable_image(
                src="/thealternativef1-cloudflare/Season5/Bye_Week/Christmas/44250.jpg",
                float="right",
                width="680px",
                margin_left="16px",
                margin_bottom="8px",
                margin_top="8px",
                border_radius="md",
                box_shadow="0 4px 12px rgba(0,0,0,0.3)",
            ),
            rx.text(
                "What stands out most, is Cadillac. The team has, so far, been unstoppable. When they miss the top step of the podium, they still come home with larger than average points totals. A number of factors have come together for the team to find this success, but what makes the success notable is the consistency and dominance. There has never been a constructor to run a championship from lights out to chequered flag. This could be the season it happens. In fact, there has only been one championship in league history where the winner led from start to finish. That was Nick in Season 2 for the driver's championship.",
                color="#E0E0E0",
                font_size="md",
                line_height="1.7",
            ),
            width="100%",
            margin_bottom="4",
        ),

        rx.box(
            zoomable_image(
                src="/thealternativef1-cloudflare/Season5/Bye_Week/Christmas/44251.jpg",
                float="left",
                width="680px",
                margin_right="16px",
                margin_bottom="8px",
                margin_top="8px",
                border_radius="md",
                box_shadow="0 4px 12px rgba(0,0,0,0.3)",
            ),
            rx.text(
                "Only six drivers have ever lead the championship, and of those six, only two have ever secured a title. Nick and Joshua stand alone as giants of the league. This season, like many others, has seen lead changes as well for this side of the championship. Seemingly, unless Nick has a miraculous final stint here, a new statistic will be driven out of this season. That is, no championship has ever been won without Joshua or Nick having led it for at least one race. If Nick manages to take back the lead even just for a moment, then that statistic becomes even more precise with simply, no championship has ever been won without Nick contesting it.",
                color="#E0E0E0",
                font_size="md",
                line_height="1.7",
            ),
            width="100%",
            margin_bottom="4",
        ),

        "With all this said, what other unique statistics are lying around in the shadows of this season?",

        rx.unordered_list(
            rx.list_item("Season 5 has the most number of unique winners of feature races, with six drivers stepping all the way up the podium. Season 4 previously held this record with five unique winners.", margin_bottom="2"),
            rx.list_item("Additionally, all six have won in consecutive nature starting with Leo in Spa and ending with Jaden in Bahrain.", margin_bottom="2"),
            rx.list_item("Joshua has climbed into second all time, surpassing league co-founder Erick.", margin_bottom="2"),
            rx.list_item("Double the sprints, double the madness. This season will host six sprints, twice the amount any other season has hosted.", margin_bottom="2"),
            rx.list_item("Six of eight constructors have held a trophy on the podium this season, with only Audi and Williams missing out so far.", margin_bottom="2"),
            rx.list_item("Five drivers have secured a fastest lap, besting Season 2, 3, and 4's tied record of four.", margin_bottom="2"),
            rx.list_item("Jairo has moved into second all time in total wins with nine, surpassing Joshua who has eight.", margin_bottom="2"),
            rx.list_item("Finally, with 15 drivers assembled on the grid for the season opener down under, the league set the record for the most drivers in a race.", margin_bottom="2"),
            list_style_type="disc",
            color="#E0E0E0",
            font_size="md",
            line_height="1.7",
            padding_left="24px",
            margin_bottom="4",
        ),

        rx.heading(
            "So Who is Still in Contention?",
            size="4",
            color="#00b4da",
            margin_top="6",
            margin_bottom="3",
            font_family="Outfit",
        ),

        "The championships are still rather wide open. The podium for the constructor championship is still accessible for every single constructor. Yes, Audi and Williams will need nothing short of a virgin birth type miracle, but 'tis the season. For the driver championship, we do have a few drivers who can no longer stand on the podium and secure a trophy. All four rookies, along with Boz, Eddie, and Brently are unfortunately eliminated from the driver championship contention. However, their teams are not out just yet so all efforts must be all hands on deck.",

        rx.box(
            zoomable_image(
                src="/thealternativef1-cloudflare/Season5/Bye_Week/Christmas/44233.jpg",
                float="right",
                width="680px",
                margin_left="16px",
                margin_bottom="8px",
                margin_top="8px",
                border_radius="md",
                box_shadow="0 4px 12px rgba(0,0,0,0.3)",
            ),
            rx.text(
                "Speaking of trophies, they are well underway for production. Digital displays allow drivers to review each race, along with their season totals for both their team and themselves. All modelled after modern F1 steering wheels, and allowing for display of a model F1 car on the integrated trophy stand. See below for an example of Jelly's Imola GP display and the loading display.",
                color="#E0E0E0",
                font_size="md",
                line_height="1.7",
            ),
            width="100%",
            margin_bottom="4",
        ),

        rx.box(
            image_carousel(["/thealternativef1-cloudflare/Season5/Bye_Week/Christmas/44253.gif", "/thealternativef1-cloudflare/Season5/Bye_Week/Christmas/44252.jpg"]),
            width="100%",
            margin_y="4",
        ),

        rx.heading(
            "Rumor Mill Round Up",
            size="4",
            color="#00b4da",
            margin_top="6",
            margin_bottom="3",
            font_family="Outfit",
        ),

        "There are a number of rumors circulating around the league this time of year. Silly season seems to have awoken itself as Jelly and Patrick have both begun talks with potential teammates. Both are on a one-year contract with Cadillac, so it is not unexpected. However, with their current success it is a bit unusual.",

        "Other rumors around the league continue to persist around the Tavera brothers, Boz, and Brently. Will any of them make an appearance in the great state of Texas? Will Erick make a full time comeback next season? Will Brently secure the league's broadcasting rights? No answers just yet, but speculation continues to circle.",

        "Finally, with the season beginning its proverbial fourth quarter, many drivers are claiming to lock in. Will these reignited commitments allow for shakeups up and down the grid? Could Boz enable an Audi resurgence? Could Joshua potentially return to preseason form? From Jelly to Nick, the driver championship really is still mathematically open. With a DNF here or there, things really could shift between now and the chequered flag in Singapore.",
    ],
    "image": "/thealternativef1-cloudflare/Season5/Bye_Week/Christmas/44255.jpg",
    "author": "Patrick",
    "date": "December 23, 2026",
    "season": 5,
}
