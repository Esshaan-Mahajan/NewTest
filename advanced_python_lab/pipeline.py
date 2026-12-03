import inspect
import time
from functools import wraps
from pydantic import BaseModel, Field, ValidationError
import asyncio
from itertools import islice
from collections.abc import Iterator
from contextlib import contextmanager

def measure_time(func):
    if inspect.iscoroutinefunction(func):
        @wraps(func)
        async def async_wrapper(*args, **kwargs):
            start = time.perf_counter()
            try:
                return await func(*args, **kwargs)
            finally:
                elapsed = time.perf_counter() - start
                print(f"[timer] {func.__name__} took {elapsed:.4f} seconds")
        return async_wrapper
        
    @wraps(func)
    def sync_wrapper(*args, **kwargs):
        start = time.perf_counter()
        try:
            return func(*args, **kwargs)
        finally:
            elapsed = time.perf_counter() - start
            print(f"[timer] {func.__name__} took {elapsed:.4f} seconds")
        
    return sync_wrapper


@contextmanager
def pipeline_session(name: str):
    print(f"--- Starting {name} ---")
    try:
        yield
    finally:
        print(f"--- Finished {name} ---")


class DocumentChunk(BaseModel):
    chunk_id: int
    text : str
    score: float = Field(ge=0.0, le = 1.0)





def stream_chunks(total_lines :int = 10_000)-> Iterator[DocumentChunk]:
    for i in range(1, total_lines+1):
        score = round((i%101/100), 2)
        yield DocumentChunk(
            chunk_id=i,
            text=f"Simulated document line {i}: vector embedding payload.",
            score=score,
        )




async def simulate_llm_call(chunk: DocumentChunk) -> str:
    await asyncio.sleep(0.5)  # Simulate network latency
    return f"Chunk #{chunk.chunk_id} (score={chunk.score}): summary generated"




@measure_time
async def process_batch(chunks: list[DocumentChunk]) -> list[str]:
    tasks = [simulate_llm_call(chunk) for chunk in chunks]
    results = await asyncio.gather(*tasks)
    return results


async def main() -> None:
    with pipeline_session("Layer 4 Simulator"):
        # 1. Verify Pydantic validation catches out-of-range scores
        try:
            DocumentChunk(chunk_id=0, text="Invalid test", score=1.5)
        except ValidationError as e:
            print(f"[VALIDATION CAUGHT] {e.errors()[0]['msg']}")

        # 2. Lazily pull only the first 10 chunks from a 10,000-line stream
        chunk_stream = stream_chunks(10_000)
        first_batch = list(islice(chunk_stream, 50))

        # 3. Process all 10 concurrently (~0.5s total instead of ~5.0s)
        results = await process_batch(first_batch)
        for line in results:
            print(line)


if __name__ == "__main__":
    asyncio.run(main())