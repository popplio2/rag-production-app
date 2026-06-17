from google import genai
from llama_index.readers.file import PDFReader
from llama_index.core.node_parser import SentenceSplitter
from dotenv import load_dotenv

load_dotenv()

client = genai.Client()
# read pdf, split sentences into chunks, embed them, and store in vector db
EMBED_MODEL = "text-embedding-004"
EMBED_DIM = 3072