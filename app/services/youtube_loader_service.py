# app/services/youtube_loader.py
from langchain_community.document_loaders import YoutubeLoader

class YoutubeTranscriptLoader:
    def load(self, url: str):
        loader = YoutubeLoader.from_youtube_url(
            url,
            add_video_info=False,
            language=["en", "en-US"]
        )
        return loader.load()
