import json
import os

# -----------------------------
# Video Class
# -----------------------------

class Video:
    def __init__(self, title, category, duration):
        self.title = title
        self.category = category
        self.duration = duration
        self.likes = 0
        self.views = 0

    def play(self):
        self.views += 1
        print(f"\n▶ Now Playing: {self.title}")
        print(f"Category : {self.category}")
        print(f"Duration : {self.duration}")
        print("Enjoy your video!\n")

    def like(self):
        self.likes += 1

    def to_dict(self):
        return {
            "title": self.title,
            "category": self.category,
            "duration": self.duration,
            "likes": self.likes,
            "views": self.views
        }

# -----------------------------
# Platform Class
# -----------------------------

class VideoPlatform:

    def __init__(self):
        self.filename = "videos.json"
        self.videos = []
        self.load_videos()

    # -------------------------

    def save_videos(self):
        data = []

        for video in self.videos:
            data.append(video.to_dict())

        with open(self.filename, "w") as file:
            json.dump(data, file, indent=4)

    # -------------------------

    def load_videos(self):

        if os.path.exists(self.filename):

            with open(self.filename, "r") as file:

                data = json.load(file)

                for item in data:

                    video = Video(
                        item["title"],
                        item["category"],
                        item["duration"]
                    )

                    video.likes = item["likes"]
                    video.views = item["views"]

                    self.videos.append(video)

    # -------------------------

    def add_video(self):

        title = input("Enter video title: ")
        category = input("Enter category: ")
        duration = input("Enter duration: ")

        self.videos.append(Video(title, category, duration))

        self.save_videos()

        print("\nVideo uploaded successfully!\n")

    # -------------------------

    def view_videos(self):

        if not self.videos:
            print("\nNo videos available.\n")
            return

        print("\n========= VIDEO LIBRARY =========")

        for i, video in enumerate(self.videos, 1):

            print(f"""
{i}. {video.title}
Category : {video.category}
Duration : {video.duration}
Views : {video.views}
Likes : {video.likes}
""")

    # -------------------------

    def search_video(self):

        keyword = input("Enter title: ").lower()

        found = False

        for video in self.videos:

            if keyword in video.title.lower():

                print(f"""
Found!

Title : {video.title}
Category : {video.category}
Duration : {video.duration}
Views : {video.views}
Likes : {video.likes}
""")

                found = True

        if not found:
            print("No video found.")

    # -------------------------

    def play_video(self):

        self.view_videos()

        if not self.videos:
            return

        choice = int(input("Select video number: ")) - 1

        if 0 <= choice < len(self.videos):

            self.videos[choice].play()

            self.save_videos()

        else:
            print("Invalid choice.")

    # -------------------------

    def like_video(self):

        self.view_videos()

        if not self.videos:
            return

        choice = int(input("Select video number: ")) - 1

        if 0 <= choice < len(self.videos):

            self.videos[choice].like()

            self.save_videos()

            print("Video liked!")

        else:
            print("Invalid choice.")

    # -------------------------

    def trending(self):

        if not self.videos:
            print("No videos available.")
            return

        print("\n====== TRENDING VIDEOS ======")

        videos = sorted(
            self.videos,
            key=lambda x: x.likes,
            reverse=True
        )

        for video in videos:

            print(f"""
{video.title}
Likes : {video.likes}
Views : {video.views}
""")


# -----------------------------
# Main Program
# -----------------------------

platform = VideoPlatform()

while True:

    print("""
========== VIDEO STREAMING PLATFORM ==========

1. Upload Video
2. View Videos
3. Search Video
4. Play Video
5. Like Video
6. Trending Videos
7. Exit
""")

    choice = input("Enter choice: ")

    if choice == "1":
        platform.add_video()

    elif choice == "2":
        platform.view_videos()

    elif choice == "3":
        platform.search_video()

    elif choice == "4":
        platform.play_video()

    elif choice == "5":
        platform.like_video()

    elif choice == "6":
        platform.trending()

    elif choice == "7":
        print("Thank you for using Video Streaming Platform!")
        break

    else:
        print("Invalid choice.")