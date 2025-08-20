# tools.py
import os
from crewai_tools import YoutubeChannelSearchTool

import os
os.environ["OPENAI_API_KEY"] = "dummy"

yt_tools = YoutubeChannelSearchTool(
    youtube_channel_handle="@TechWithTim",
)