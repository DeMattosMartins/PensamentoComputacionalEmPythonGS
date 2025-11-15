# Módulo simples para salvar/carregar perfis em JSON
import json
from typing import List
from models import Perfil

DB_FILE = "profiles.json"

def save_profiles(profiles: List[Perfil], path=DB_FILE):
    with open(path, "w", encoding="utf-8") as f:
        json.dump([p.to_dict() for p in profiles], f, ensure_ascii=False, indent=2)

def load_profiles(path=DB_FILE):
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
            return [Perfil.from_dict(d) for d in data]
    except FileNotFoundError:
        return []

def append_profile(profile: Perfil, path=DB_FILE):
    profiles = load_profiles(path)
    profiles.append(profile)
    save_profiles(profiles, path)