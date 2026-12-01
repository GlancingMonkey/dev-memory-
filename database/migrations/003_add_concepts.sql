BEGIN;

-- 기존 행과 개념을 지정하지 않은 새 행은 빈 배열을 사용한다.
ALTER TABLE public.snippets
    ADD COLUMN IF NOT EXISTS concepts TEXT[] NOT NULL DEFAULT '{}'::text[];

CREATE INDEX IF NOT EXISTS idx_snippets_concepts
    ON public.snippets USING GIN (concepts);

COMMIT;
