from itertools import islice

import pytest
from pydantic import ValidationError

from advanced_python_lab.pipeline import (
    DocumentChunk,
    process_batch,
    stream_chunks,
)


def test_valid_document_chunk():
    chunk = DocumentChunk(chunk_id=1, text="Sample embedding text", score=0.75)
    assert chunk.chunk_id == 1
    assert chunk.text == "Sample embedding text"
    assert chunk.score == 0.75


def test_invalid_document_chunk_score_out_of_range():
    with pytest.raises(ValidationError):
        DocumentChunk(chunk_id=2, text="Bad high score", score=1.25)

    with pytest.raises(ValidationError):
        DocumentChunk(chunk_id=3, text="Bad low score", score=-0.05)


async def test_stream_chunks_and_process_batch():
    batch = list(islice(stream_chunks(10_000), 10))
    assert len(batch) == 10
    assert all(isinstance(item, DocumentChunk) for item in batch)

    results = await process_batch(batch)
    assert len(results) == 10
