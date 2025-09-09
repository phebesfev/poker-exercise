# table schema
CREATE TABLE IF NOT EXISTS hands (
  id UUID PRIMARY KEY,
  created_at TIMESTAMPTZ DEFAULT now(),
  stack_setting JSONB NOT NULL,
  dealer INTEGER,
  small_blind INTEGER,
  big_blind INTEGER,
  hole_cards JSONB,
  board_cards JSONB,
  actions TEXT,
  short_actions TEXT,
  result JSONB
);
