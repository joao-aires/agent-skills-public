-- Initial schema for M0 (ticket #10, merged).
CREATE TABLE clinics (id uuid PRIMARY KEY, name text NOT NULL, time_zone text NOT NULL);
CREATE TABLE slots (
  id uuid PRIMARY KEY,
  clinic_id uuid NOT NULL REFERENCES clinics(id),
  starts_at timestamptz NOT NULL,
  published boolean NOT NULL DEFAULT false
);
CREATE TABLE bookings (
  id uuid PRIMARY KEY,
  slot_id uuid NOT NULL REFERENCES slots(id),
  patient_id text NOT NULL,
  created_at timestamptz NOT NULL DEFAULT now()
);
