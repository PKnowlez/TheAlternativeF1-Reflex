import reflex as rx
from the_alternative_f1.articles.components import zoomable_image, image_carousel

article = {
    "title": "A Race For The Ages",
    "blurb": "The washed wonder returns to the top step. Was all my slander enough to awaken the beast?",
    "content": [
        "So what the hell was that Joshua? Honestly Jelly too? Jairo and Jaden, kickass races, Newman too. Speaking of Newman, he's solo carrying Haas, what a GOAT. And he overtook Del in the standings. Maybe he was the real star of this race and not that washed guy Jairo. Patrick, Nick, Leo, and Del, do better, I wanna see W I N S from y'all none of this bogus mid-field garbage. Now, there's one driver I haven't mentioned yet, the greatest Audi driver in league history, my personal GOAT, Evelo has leapt into the lead of the rookie of the year race.",

        "Well I heard you wankers were upset about the length of the last article. So here's a bit more I guess. All I've learned is that, with 5 races left Joshua can't out win Jairo's historic Season 4 run. So all that pre-season jawing was cap, cap, cap. Yeah you heard me Mr. Red Bull. I'm talking straight to you ok buddy. Pull it together. Or don't, honestly who cares this title fight is getting better because of the sheer silliness. Maybe Jaden's third place isn't under threat by the McLaren master as much as it is by the Mercedes monster. So let's get some memes flowing. First, qualifying. We've got Red Bull drama, tire strategies, rookie errors from rookies and vets, and frankly some beautiful smack talk.",

        rx.box(
            image_carousel(["/thealternativef1-cloudflare/Season5/Race_Recap/Abu Dhabi/Screenshot_2026-12-03_9.04.34_PM.png", "/thealternativef1-cloudflare/Season5/Race_Recap/Abu Dhabi/Screenshot_2026-12-03_9.06.21_PM.png", "/thealternativef1-cloudflare/Season5/Race_Recap/Abu Dhabi/Screenshot_2026-12-03_9.08.05_PM.png", "/thealternativef1-cloudflare/Season5/Race_Recap/Abu Dhabi/Screenshot_2026-12-03_9.09.32_PM.png", "/thealternativef1-cloudflare/Season5/Race_Recap/Abu Dhabi/Screenshot_2026-12-03_9.12.53_PM.png", "/thealternativef1-cloudflare/Season5/Race_Recap/Abu Dhabi/Screenshot_2026-12-03_9.14.23_PM.png", "/thealternativef1-cloudflare/Season5/Race_Recap/Abu Dhabi/Screenshot_2026-12-03_9.16.23_PM.png"]),
            width="100%",
            margin_y="4",
        ),

        "",

        "",

        rx.grid(
            zoomable_image(
                src="/thealternativef1-cloudflare/Season5/Race_Recap/Abu Dhabi/Screenshot_2026-12-04_8.41.30_AM.png",
                width="100%",
                height="auto",
                object_fit="contain",
                display="block",
                border_radius="md",
            ),
            zoomable_image(
                src="/thealternativef1-cloudflare/Season5/Race_Recap/Abu Dhabi/Screenshot_2026-12-04_8.43.06_AM.png",
                width="100%",
                height="auto",
                object_fit="contain",
                display="block",
                border_radius="md",
            ),
            zoomable_image(
                src="/thealternativef1-cloudflare/Season5/Race_Recap/Abu Dhabi/Screenshot_2026-12-04_8.48.30_AM.png",
                width="100%",
                height="auto",
                object_fit="contain",
                display="block",
                border_radius="md",
            ),
            zoomable_image(
                src="/thealternativef1-cloudflare/Season5/Race_Recap/Abu Dhabi/Screenshot_2026-12-04_8.50.56_AM.png",
                width="100%",
                height="auto",
                object_fit="contain",
                display="block",
                border_radius="md",
            ),
            zoomable_image(
                src="/thealternativef1-cloudflare/Season5/Race_Recap/Abu Dhabi/Screenshot_2026-12-04_8.56.07_AM.png",
                width="100%",
                height="auto",
                object_fit="contain",
                display="block",
                border_radius="md",
            ),
            zoomable_image(
                src="/thealternativef1-cloudflare/Season5/Race_Recap/Abu Dhabi/Screenshot_2026-12-04_8.57.55_AM.png",
                width="100%",
                height="auto",
                object_fit="contain",
                display="block",
                border_radius="md",
            ),
            zoomable_image(
                src="/thealternativef1-cloudflare/Season5/Race_Recap/Abu Dhabi/Screenshot_2026-12-04_8.59.01_AM.png",
                width="100%",
                height="auto",
                object_fit="contain",
                display="block",
                border_radius="md",
            ),
            zoomable_image(
                src="/thealternativef1-cloudflare/Season5/Race_Recap/Abu Dhabi/Screenshot_2026-12-04_9.05.24_AM.png",
                width="100%",
                height="auto",
                object_fit="contain",
                display="block",
                border_radius="md",
            ),
            zoomable_image(
                src="/thealternativef1-cloudflare/Season5/Race_Recap/Abu Dhabi/Screenshot_2026-12-04_8.45.51_AM.png",
                width="100%",
                height="auto",
                object_fit="contain",
                display="block",
                border_radius="md",
            ),
            zoomable_image(
                src="/thealternativef1-cloudflare/Season5/Race_Recap/Abu Dhabi/Screenshot_2026-12-04_9.03.38_AM.png",
                width="100%",
                height="auto",
                object_fit="contain",
                display="block",
                border_radius="md",
            ),
            columns="2",
            spacing="3",
            width="100%",
            margin_y="4",
        ),
    ],
    "image": "/thealternativef1-cloudflare/Season5/Race_Recap/Abu Dhabi/42974.jpg",
    "author": "The Intern",
    "date": "December 3, 2026",
    "season": 5,
}
