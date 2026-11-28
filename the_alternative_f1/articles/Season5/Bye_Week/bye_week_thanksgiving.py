import reflex as rx
from the_alternative_f1.articles.components import zoomable_image, image_carousel

article = {
    "title": "What are the odds?",
    "blurb": "So you think you've got a chance to win it all? In a season unlike any other, technically you just might.",
    "content": [
        "The league is 8 races into a historic 14 race season. With half of the sprint races complete and just over half of the feature races finalized, a few major trends have appeared. Historically, this season is tied with Season 4 for the number of unique feature race winners. In S4 it took 10 feature races, while this season it has only taken 7. Looking across other seasons, the league has reached maximum numbers of unique feature race winners in as little as 8 feature races (Season 2 and Season 3) and at most in 15 feature races (Season 1). With sprints included in this statistic, Season 5 has the most unique race winners with 6 different drivers winning races.",

        "Comparing this season to other seasons, front runners are spread in a rather standard way that has been seen before on a number of occasions. Below, is the spread for the top four teams and full field per season:",

        rx.unordered_list(
            rx.list_item("Season 5 71.5 points and 234.5 points", margin_bottom="2"),
            rx.list_item("Season 4 104 points and 194 points", margin_bottom="2"),
            rx.list_item("Season 3 67 points and 149 points", margin_bottom="2"),
            rx.list_item("Season 2 42 points and 208 points", margin_bottom="2"),
            rx.list_item("Season 1 230 points and 269 points", margin_bottom="2"),
            list_style_type="disc",
            color="#E0E0E0",
            font_size="md",
            line_height="1.7",
            padding_left="24px",
            margin_bottom="4",
        ),

        "With 6 races and 3 sprints remaining, along with a number of bonus points per race, there is a total of 327 points left for a team to score (1-2 all races and sprints + 24 bonus points). Examining the standings, down through 5th place Mercedes, a team can surpass Cadillac with 1-2s in all of the remaining races and sprints (along with all 4 bonus points per race). This is because scoring a 3-4 finish is only 195 points, giving a spread of 132 points to Cadillac if they were to simply finish 3-4 for each race going forward.",

        "Let's take a moment to review each team's path to victory. For the most part this will be an analytical best path to win conversation. However, The Intern has requested that they provide a lookback at a few of their favorite memes per team from this season. Additionally, for some of our beloved front running drivers, there might even be some new tomfoolery.",

        rx.heading(
            "Front Runners",
            size="4",
            color="#00b4da",
            margin_top="6",
            margin_bottom="3",
            font_family="Outfit",
        ),

        "For Ferrari, the championship is still completely in their hands. If they run the table and finish 1-2 in each race and sprint, they will win the championship. No matter what Cadillac does, including if scoring all the bonus points, Ferrari will cover. Though, a more likely path is by outscoring Cadillac by 6 points per race and by 1 point in the sprints. This is essentially placing 1st and 5th each race with one bonus point while Cadillac places 2nd and 4th with no bonus points. This means Jaden needs to come out swinging with wins and Leo needs to avoid any silly contact, spins, and penalties. If Jaden does come out with a few back-to-back wins, he would become the 6th feature race winner this season, pushing this season into the outright lead in that statistic.",

        "The task grows a bit for McLaren but is similarly doable by outscoring Cadillac by 11 points per race. In this scenario Cadillac would need to average 2nd and 5th while McLaren would need to average 1st and 4th. The Papaya can also run the table and take the win away from Cadillac. However, there is a bit more ambiguity in there since they are third and Ferrari still stands in their way. But 1-2 finishes more than likely score a championship for the dynamic veteran duo.",

        "For Red Bull, unfortunately, the task might not be possible based on previous driver records and current streakiness. However, to make it happen, the duo needs to score 12 points more than Cadillac per race. Realistically to do this, they must average 1st and at least 2 points from their second driver with Cadillac averaging 3rd place and a DNF per race. There are other permutations of this analysis that do not require Cadillac DNFs, but realistically this is the most feasible path because of both Ferrari and McLaren gaining ground over the last few races, and Eddie's likelihood to #ThinkDifferent.",

        rx.box(
            image_carousel(["/thealternativef1-cloudflare/Season5/Race_Recap/Brazil/b6.png", "/thealternativef1-cloudflare/Season5/Race_Recap/Brazil/b5.gif", "/thealternativef1-cloudflare/Season5/Race_Recap/Brazil/br1.png", "/thealternativef1-cloudflare/Season5/Race_Recap/Imola/i2.png", "/thealternativef1-cloudflare/Season5/Race_Recap/Brazil/br10.png", "/thealternativef1-cloudflare/Season5/Race_Recap/Silverstone/s4.png", "/thealternativef1-cloudflare/Season5/Race_Recap/Imola/i9.png", "/thealternativef1-cloudflare/Season5/Race_Recap/Miami/m4.png", "/thealternativef1-cloudflare/Season5/Race_Recap/Monza/m4.gif", "/thealternativef1-cloudflare/Season5/Race_Recap/Silverstone/s1.png", "/thealternativef1-cloudflare/Season5/Race_Recap/Spa/s2.png", "/thealternativef1-cloudflare/Season5/Race_Recap/Spa/s3.gif", "/thealternativef1-cloudflare/Season5/Race_Recap/Spa/s7.png", "/thealternativef1-cloudflare/Season5/Race_Recap/Suzuka/s5.gif"]),
            width="100%",
            margin_y="4",
        ),

        rx.heading(
            "Midfield",
            size="4",
            color="#00b4da",
            margin_top="6",
            margin_bottom="3",
            font_family="Outfit",
        ),

        "For Mercedes, we are teetering on the requirement of a double DNF for Cadillac per race to work. The true requirement is to outscore Cadillac by 21 points per race and a point per sprint. Which, for a team with only one driver consistently racing, is an extremely challenging reality to face. It is certainly possible, however, pigs will likely fly before it happens.",

        "Haas is in a similar boat, needing to outscore Cadillac by 29 points per race. This, in the most opportunistic scenarios, might be a task too tall this season. But still mathematically possible, even if the Cadillac duo finishes races low in the standings each week. If the Haas duo does begin to average 29 points per race, there is a real possibility that both Brently and Matthew will earn their first win during that run which would only add to this historic season even more.",

        rx.grid(
            zoomable_image(
                src="/thealternativef1-cloudflare/Season5/Preseason/Vegas/V13.png",
                width="100%",
                height="auto",
                object_fit="contain",
                display="block",
                border_radius="md",
            ),
            zoomable_image(
                src="/thealternativef1-cloudflare/Season5/Race_Recap/Miami/m11.png",
                width="100%",
                height="auto",
                object_fit="contain",
                display="block",
                border_radius="md",
            ),
            zoomable_image(
                src="/thealternativef1-cloudflare/Season5/Race_Recap/Miami/m12.png",
                width="100%",
                height="auto",
                object_fit="contain",
                display="block",
                border_radius="md",
            ),
            zoomable_image(
                src="/thealternativef1-cloudflare/Season5/Race_Recap/Miami/m2.png",
                width="100%",
                height="auto",
                object_fit="contain",
                display="block",
                border_radius="md",
            ),
            zoomable_image(
                src="/thealternativef1-cloudflare/Season5/Race_Recap/Miami/m6.png",
                width="100%",
                height="auto",
                object_fit="contain",
                display="block",
                border_radius="md",
            ),
            zoomable_image(
                src="/thealternativef1-cloudflare/Season5/Race_Recap/Silverstone/s3.png",
                width="100%",
                height="auto",
                object_fit="contain",
                display="block",
                border_radius="md",
            ),
            zoomable_image(
                src="/thealternativef1-cloudflare/Season5/Race_Recap/Silverstone/s8.png",
                width="100%",
                height="auto",
                object_fit="contain",
                display="block",
                border_radius="md",
            ),
            zoomable_image(
                src="/thealternativef1-cloudflare/Season5/Race_Recap/Spa/s10.png",
                width="100%",
                height="auto",
                object_fit="contain",
                display="block",
                border_radius="md",
            ),
            zoomable_image(
                src="/thealternativef1-cloudflare/Season5/Race_Recap/Brazil/br8.png",
                width="100%",
                height="auto",
                object_fit="contain",
                display="block",
                border_radius="md",
            ),
            columns="3",
            spacing="3",
            width="100%",
            margin_y="4",
        ),

        rx.heading(
            "Back Markers",
            size="4",
            color="#00b4da",
            margin_top="6",
            margin_bottom="3",
            font_family="Outfit",
        ),

        "Outscoring Cadillac by 38.5 points per race will allow Audi to overcome the deficit. However, this is a greater average per race than any team has scored in a single race all season with both Cadillac (Australia) and McLaren (Suzuka) scoring 37 points. While certainly not impossible, we would need to see Boz return with immaculate form and Evelo begin to cement himself as one of the greatest rookies of all time. All while still needing Cadillac to double DNF in multiple races.",

        "For our last place constructor, Williams, the odds are nearly impossible. The math is still on their side but they need full league DNFs and double podiums, which means days where both drivers show up and race. So far, the team's track record says 7th overall might be a major win.",

        rx.box(
            image_carousel(["/thealternativef1-cloudflare/Season5/Race_Recap/Spa/s4.png", "/thealternativef1-cloudflare/Season5/Race_Recap/Suzuka/s13.png", "/thealternativef1-cloudflare/Season5/Preseason/Mexico/mex6.png", "/thealternativef1-cloudflare/Season5/Preseason/Mexico/mex7.png", "/thealternativef1-cloudflare/Season5/Preseason/Vegas/V1.png"]),
            width="100%",
            margin_y="4",
        ),

        rx.heading(
            "Cadillac",
            size="4",
            color="#00b4da",
            margin_top="6",
            margin_bottom="3",
            font_family="Outfit",
        ),

        "Finally, Cadillac, our current leaders, simply can allow their opponents to outscore them, on average, by the following averages per race and sprint and still come away with the championship:",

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

        rx.grid(
            zoomable_image(
                src="/thealternativef1-cloudflare/Season5/Race_Recap/Miami/m8.png",
                width="100%",
                height="auto",
                object_fit="contain",
                display="block",
                border_radius="md",
            ),
            zoomable_image(
                src="/thealternativef1-cloudflare/Season5/Race_Recap/Australia/a5.gif",
                width="100%",
                height="auto",
                object_fit="contain",
                display="block",
                border_radius="md",
            ),
            zoomable_image(
                src="/thealternativef1-cloudflare/Season5/Preseason/Vegas/V16.png",
                width="100%",
                height="auto",
                object_fit="contain",
                display="block",
                border_radius="md",
            ),
            zoomable_image(
                src="/thealternativef1-cloudflare/Season5/Race_Recap/Spa/s5.png",
                width="100%",
                height="auto",
                object_fit="contain",
                display="block",
                border_radius="md",
            ),
            zoomable_image(
                src="/thealternativef1-cloudflare/Season5/Race_Recap/Spa/s8.png",
                width="100%",
                height="auto",
                object_fit="contain",
                display="block",
                border_radius="md",
            ),
            zoomable_image(
                src="/thealternativef1-cloudflare/Season5/Race_Recap/Imola/i5.png",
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

        rx.heading(
            "Driver Championship",
            size="4",
            color="#00b4da",
            margin_top="6",
            margin_bottom="3",
            font_family="Outfit",
        ),

        "Welcome to The Intern's portion of the show folks. Yes, I will be authoring the analysis for the top 5 drivers. Mostly because I want to roast each of you senselessly. But also because Patrick is tired of typing I guess?",

        "Let's start it off with a little overall analysis. You nerds are so much better than last year, or maybe way worse, not really sure. But it means that 5th place is only 56 points behind this season. Yeah, just two wins and a reasonable performance in a sprint separates Jairo and Jelly. And, the top 5 is made up of 5 different teams. Honestly gang, that is pretty lit or whatever the kids are saying today. ",

        "So let's talk about Jairo. This guy...last season he was leading the league at this point. Now he is washed and in 5th. (Ok not as washed as like Patrick who isn't even in the top 5, but still washed.) And if I hear any of you say \"cap, cap, cap\" on that verdict, you can suck my ****. Ok, ok, back to how can Jairo win the championship? Yeah he probably cant. Maybe Randy can show up and murder the top 4 each race? That seems like the best choice, no cap. Or I guess, he can win out. I think that probably does it. Didn't do the math tho. Let's be realistic, a podium finish gets him a sick trophy so maybe that's the real win this season.",

        "So yeah, Jairo is \"in it\" but like, not really. Now Nick on the other had, is...pretty much in the same position actually. The legend himself has been stuck in no-man's land this season. Can't consistently win, can't stop yelling about the battery, and can't stop getting touched by other drivers either. Pause. Ok, so what's he possibly got? Well only about a win behind, so maybe I guess he could get all the way up and win it all. But maybe more importantly for his legacy, getting ahead of Jaden and snubbing the controllers from a podium position. Will he listen to Palpatine, \"Good! Use your aggressive feelings, boy. Let the hate flow through you,\" or will he fall to 5th and finish the lowest he ever has in league history? My vote? Oh, I am all for the antihero controller narrative personally. Let's see what happens.",

        "Ok, ok, ok, we are in the top 3 now. So let's get serious. Joshua likes racing by running into people. Jaden likes waiting for those two in the front to crash, and that Jelly guy, well he's apparently fast even though last season he wasn't? Someone check if his controller is in use or not. You know what, maybe all three of the top drivers are on controllers. Oh, wait, I said I was gonna get serious, lemme lock-in for a moment.",

        "Really, if any of the top 5 run the table, they will take home the championship. Well, except Jairo. He needs one Jelly DNF to make it possible. So really, it is anyone's championship right now. But will the second half of the season yield the same drama we saw in the first? Probably, these \"drivers,\" if we can even call them that, can't help but break simple racing rules. For Jelly that means, stay ahead and stay clean. For Joshua it means, quit running into people. For Jaden it means finding new ways to get by the others to finally secure a win. For Nick, it might mean letting the rage fuel him. And finally, for Jairo, it probably means some needed luck and a new record breaking win streak.",

        "Now for each driver in the top 5 I would like to assign them a mid-season superlative. Enjoy.",

        rx.unordered_list(
            rx.list_item("Jelly: Sophomore Standout", margin_bottom="2"),
            rx.list_item("Joshua: Reckless Racer", margin_bottom="2"),
            rx.list_item("Jaden: Winless Wonder", margin_bottom="2"),
            rx.list_item("Nick: Ancient Antihero", margin_bottom="2"),
            rx.list_item("Jairo: Washed What-If", margin_bottom="2"),
            list_style_type="disc",
            color="#E0E0E0",
            font_size="md",
            line_height="1.7",
            padding_left="24px",
            margin_bottom="4",
        ),

        rx.vstack(
            zoomable_image(
                src="",
                width="100%",
                border_radius="md",
                box_shadow="0 4px 12px rgba(0,0,0,0.3)",
            ),
            align_items="center",
            width="100%",
            margin_y="4",
        ),
    ],
    "image": "",
    "author": "A Joint Patrick & The Intern Production",
    "date": "November 28, 2026",
    "season": 5,
}
