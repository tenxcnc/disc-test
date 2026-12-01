-- 텐엑스 홈페이지 회원 · 주문 · 상품 테이블. Supabase > SQL Editor 에 통째로 붙여 넣고 실행합니다.

create table if not exists public.profiles (
  id uuid primary key references auth.users on delete cascade,
  email text, name text, phone text, company text,
  marketing boolean default false,
  is_admin boolean not null default false,
  created_at timestamptz not null default now()
);
create table if not exists public.products (
  id uuid primary key default gen_random_uuid(),
  name text not null, description text, price integer not null check (price >= 100),
  active boolean not null default true,
  created_at timestamptz not null default now()
);
create table if not exists public.orders (
  id uuid primary key default gen_random_uuid(),
  user_id uuid not null references auth.users,
  product_id uuid references public.products,
  product_name text not null, amount integer not null,
  buyer_name text, buyer_email text,
  status text not null default 'pending',   -- pending / paid / failed / canceled
  payment_key text, method text, paid_at timestamptz,
  created_at timestamptz not null default now()
);

-- 가입하면 프로필 한 줄을 자동으로 만든다
create or replace function public.handle_new_user() returns trigger language plpgsql security definer set search_path = public as $$
begin
  insert into public.profiles (id, email, name, phone, company, marketing)
  values (new.id, new.email, new.raw_user_meta_data->>'name', new.raw_user_meta_data->>'phone',
          new.raw_user_meta_data->>'company', coalesce((new.raw_user_meta_data->>'marketing')::boolean, false));
  return new;
end $$;
drop trigger if exists on_auth_user_created on auth.users;
create trigger on_auth_user_created after insert on auth.users for each row execute function public.handle_new_user();

create or replace function public.is_admin() returns boolean language sql stable security definer set search_path = public as $$
  select coalesce((select is_admin from public.profiles where id = auth.uid()), false)
$$;

-- 주문 만들기 : 금액은 화면이 아니라 상품 가격에서 가져온다
create or replace function public.create_order(p_product uuid) returns public.orders language plpgsql security definer set search_path = public as $$
declare p public.products; me public.profiles; o public.orders;
begin
  if auth.uid() is null then raise exception '로그인이 필요합니다'; end if;
  select * into p from public.products where id = p_product and active;
  if not found then raise exception '판매 중인 상품이 아닙니다'; end if;
  select * into me from public.profiles where id = auth.uid();
  insert into public.orders (user_id, product_id, product_name, amount, buyer_name, buyer_email)
  values (auth.uid(), p.id, p.name, p.price, me.name, me.email) returning * into o;
  return o;
end $$;

alter table public.profiles enable row level security;
alter table public.products enable row level security;
alter table public.orders   enable row level security;

-- 회원 : 본인 것만 보고 고친다. 관리자는 전부 본다.
create policy "profiles read"   on public.profiles for select using (id = auth.uid() or public.is_admin());
create policy "profiles update" on public.profiles for update using (id = auth.uid()) with check (id = auth.uid());
-- 일반 회원이 스스로 관리자 권한을 주지 못하게 막는다
revoke update on public.profiles from authenticated;
grant update (name, phone, company, marketing) on public.profiles to authenticated;

-- 상품 : 판매 중인 것은 누구나 본다. 등록과 수정은 관리자만.
create policy "products read"  on public.products for select using (active or public.is_admin());
create policy "products write" on public.products for all using (public.is_admin()) with check (public.is_admin());

-- 주문 : 본인 것만 본다. 관리자는 전부 본다. 만들기는 create_order 함수로만, 상태 변경은 결제 서버만.
create policy "orders read" on public.orders for select using (user_id = auth.uid() or public.is_admin());

-- 첫 관리자 지정 : 가입한 뒤 아래 한 줄의 이메일을 바꿔 실행합니다.
-- update public.profiles set is_admin = true where email = 'tenxcnc@gmail.com';
