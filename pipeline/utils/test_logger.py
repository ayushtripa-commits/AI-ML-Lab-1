from pipeline.utils.logger import get_logger

logger = get_logger()

logger.info("Pipeline Started")
logger.warning("This is a warning")
logger.error("This is an error")

print("✅ Logger Working Successfully!")