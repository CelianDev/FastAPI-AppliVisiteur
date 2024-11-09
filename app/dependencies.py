from fastapi import Depends
from supabase import Client
from app.db.supabase import get_supabase_client


def get_db() -> Client:
    supabase = get_supabase_client()
    return supabase
