#!/usr/bin/env python3
"""
Script to load sample data into the Ripple AI database
"""
import sys
import os
import json
import csv
from pathlib import Path

# Add parent directory to path so we can import backend modules
sys.path.insert(0, str(Path(__file__).parent.parent))

from backend.database import engine, SessionLocal
from backend.models import Base, Hotspot, ClimateData, SpeciesRoute

DATA_DIR = Path(__file__).parent / "backend" / "data"


def load_hotspots():
    """Load pollution hotspots from GeoJSON"""
    print("Loading hotspots...")
    path = DATA_DIR / "hotspots.geojson"
    
    if not path.exists():
        print(f"❌ File not found: {path}")
        return False
    
    with open(path, "r", encoding="utf-8") as f:
        gj = json.load(f)
    
    db = SessionLocal()
    try:
        for feat in gj["features"]:
            props = feat["properties"]
            lon, lat = feat["geometry"]["coordinates"]
            hotspot = Hotspot(
                name=props["name"],
                lat=lat,
                lon=lon,
                severity=props.get("severity", "medium"),
                pollutant_type=props.get("pollutant_type"),
                confidence=props.get("confidence", 0.9),
                image_url=props.get("image_url"),
            )
            db.add(hotspot)
        
        db.commit()
        count = db.query(Hotspot).count()
        print(f"✅ Loaded {count} hotspots")
        return True
    except Exception as e:
        print(f"❌ Error loading hotspots: {e}")
        db.rollback()
        return False
    finally:
        db.close()


def load_climate():
    """Load climate data from CSV"""
    print("Loading climate data...")
    path = DATA_DIR / "climate.csv"
    
    if not path.exists():
        print(f"❌ File not found: {path}")
        return False
    
    db = SessionLocal()
    try:
        with open(path, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                climate = ClimateData(
                    region=row["region"],
                    date=row["date"],
                    sea_surface_temp=float(row["sea_surface_temp"]),
                    rainfall_mm=float(row["rainfall_mm"]),
                    flood_risk=row["flood_risk"],
                )
                db.add(climate)
        
        db.commit()
        count = db.query(ClimateData).count()
        print(f"✅ Loaded {count} climate records")
        return True
    except Exception as e:
        print(f"❌ Error loading climate data: {e}")
        db.rollback()
        return False
    finally:
        db.close()


def load_species():
    """Load species migration routes from GeoJSON"""
    print("Loading species migration routes...")
    path = DATA_DIR / "species_routes.geojson"
    
    if not path.exists():
        print(f"❌ File not found: {path}")
        return False
    
    db = SessionLocal()
    try:
        with open(path, "r", encoding="utf-8") as f:
            gj = json.load(f)
        
        for feat in gj["features"]:
            props = feat["properties"]
            coords = feat["geometry"]["coordinates"]
            route = SpeciesRoute(
                species_name=props["species_name"],
                coordinates=coords,
                season=props.get("season"),
            )
            db.add(route)
        
        db.commit()
        count = db.query(SpeciesRoute).count()
        print(f"✅ Loaded {count} species routes")
        return True
    except Exception as e:
        print(f"❌ Error loading species routes: {e}")
        db.rollback()
        return False
    finally:
        db.close()


def main():
    print("\n" + "="*60)
    print("🚀 Ripple AI - Sample Data Loader")
    print("="*60 + "\n")
    
    # Create tables
    print("Creating database tables...")
    Base.metadata.create_all(bind=engine)
    print("✅ Database tables created\n")
    
    # Load data
    results = []
    results.append(load_hotspots())
    results.append(load_climate())
    results.append(load_species())
    
    print("\n" + "="*60)
    if all(results):
        print("✅ All data loaded successfully!")
        print("\nYou can now access the data at:")
        print("- Frontend: http://localhost:5000")
        print("- API Docs: http://127.0.0.1:8000/docs")
    else:
        print("⚠️  Some data failed to load")
    print("="*60 + "\n")


if __name__ == "__main__":
    main()
