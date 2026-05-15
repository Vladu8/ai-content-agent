stories = [
    {
        "id": 1,
        "title": "I found a strange message on my phone",
        "upvotes": 1200,
        "subreddit": "nosleep",
    },
    {
        "id": 2,
        "title": "My roommate disappeared last night",
        "upvotes": 3400,
        "subreddit": "LetsNotMeet",
    },
    {
        "id": 3,
        "title": "I heard knocking from inside my wall",
        "upvotes": 800,
        "subreddit": "nosleep",
    },
]


def filter_good_stories(story_list, minimum_upvotes):
    good_stories = []

    for story in story_list:
        if story["upvotes"] >= minimum_upvotes:
            good_stories.append(story)

    return good_stories


selected_stories = filter_good_stories(stories, 1000)

print("Selected stories:")

for story in selected_stories:
    print(f"- {story['title']} | {story['upvotes']} upvotes")