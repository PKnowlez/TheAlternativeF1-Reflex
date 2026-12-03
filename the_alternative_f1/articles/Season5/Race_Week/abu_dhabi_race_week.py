import reflex as rx
from the_alternative_f1.articles.components import zoomable_image, image_carousel

article = {
    "title": "Race Day: Abu Dhabi",
    "blurb": "An infamous track with a title fight that has the potential to become just as infamous.",
    "content": [
        "As the league heads into the race today, many drivers and constructors are filled with renewed desire and aspirations. As discussed in the most recent article, every team has a chance to take home at least a trophy, if not the title itself. The driver championship is as tight as the league typically sees and has a huge potential for shifts after today's race.",

        "So what exactly does Abu Dhabi bring as a challenge? Predominantly, tight and technical overtaking zones at the end of enormous straights. All of this is paired with the potential for high tire degradation. Meaning we may see two stops and bold one stops throughout the field. With a number of straight modes and heavy braking zones along with sweepers, the circuit will suit drivers who can remain clean side to side during an overtake. Straights pose opportunities for overtakes but battery tactics may limit the options mid-straight.",

        "The most interesting overtake available is into Turn 1. Because the start/finish straight is so short and the first turn is a medium speed corner, it will require being next to one another prior to entering the corner. However, the overtake will likely not be complete until the drivers make it through turns 2 and 3 where the outside driver has to opportunity to close the door after the first turn.",

        rx.vstack(
            zoomable_image(
                src="/thealternativef1-cloudflare/Season5/Race_Week/42862.png",
                width="100%",
                border_radius="md",
                box_shadow="0 4px 12px rgba(0,0,0,0.3)",
            ),
            align_items="center",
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

        "Haas' veteran driver Brently has begun serious negotiations with FOM for rights to broadcasts going forward. So much so he has pulled himself from the race today as well as potentially the next two coming races. This opens an opportunity for the rumored return of Erick Tavera as a reserve driver sub. However, his personal commitments have ruled him out for a race tonight.",
    ],
    "image": "/thealternativef1-cloudflare/Season5/Race_Week/42863.jpg",
    "author": "Patrick",
    "date": "December 2, 2026",
    "season": 5,
}
