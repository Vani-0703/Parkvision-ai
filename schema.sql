create table zones(id text primary key, name text);
create table slots(id text primary key, zone_id text references zones(id), status text check (status in ('vacant','occupied','reserved')) default 'vacant', confidence numeric, source text, updated_at timestamptz default now());
create table cameras(id serial primary key, name text, location text, stream_url text, is_demo boolean default true, last_detection timestamptz);
create table detections(id serial primary key, camera_id int references cameras(id), vehicles int, created_at timestamptz default now());
create table reservations(id serial primary key, slot_id text references slots(id), user_id uuid, starts_at timestamptz default now(), expires_at timestamptz not null, status text default 'active');
