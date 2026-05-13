import sys
import os

sys.path.insert(0, os.path.dirname(__file__))
from src.instagram_mcp_server import main
import asyncio
asyncio.run(main())