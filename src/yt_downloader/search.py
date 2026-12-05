import prettytable
import requests
import yt_downloader.helpers as helpers
import yt_dlp
import json


class YTClient:
    print_max_len = 70

    def query_youtube(self, query: str, num_results: int) -> dict:
        """
        Function is used to query youtube for search results of given keywords.
        """
        ydl_opts = {
            "quiet": True,
            "extract_flat": True,  # keeps extracted info minimal
        }
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            data = ydl.extract_info(f"ytsearch{num_results}:{query}", download=False)
            return data

    def show_ytresults_and_get_url(self, results: dict) -> str:
        """
        Function prints out information using prettytable about the returned youtube resulted
            and then queries the user which video to download
        Returns:
        The url for the youtube video to download
        """
        items = results["entries"]
        if len(items) == 0:
            return ""
        if len(items) == 1:
            return items[0]["url"]

        idx = 1
        table = prettytable.PrettyTable()
        table.field_names = ["Index", "Title", "Channel"]

        for item in items:
            title = item["title"]
            channel = item["channel"]

            if len(title) > self.print_max_len:
                title = helpers.truncate(title, self.print_max_len)
            if len(channel) > self.print_max_len:
                channel = helpers.truncate(channel, self.print_max_len)

            table.add_row([idx, title, channel])
            idx += 1

        print(table)

        message = "Enter Index of Video to download:"
        invalidMessage = "Enter Correct Index"
        max_input = len(results)

        selected_idx = helpers.get_num_input(
            message, invalidMessage, 1, max_input, False
        )
        return items[selected_idx - 1]["url"]
