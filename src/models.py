from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import String, ForeignKey, Text, Boolean
from sqlalchemy.orm import Mapped, mapped_column, relationship

db = SQLAlchemy()


class User(db.Model):
    __tablename__ = "user"
    id: Mapped[int] = mapped_column(primary_key=True)
    user_name: Mapped[str] = mapped_column(
        String(120), unique=False, nullable=False)
    full_name: Mapped[str] = mapped_column(
        String(120), unique=False, nullable=False)
    email: Mapped[str] = mapped_column(
        String(120), unique=True, nullable=False)
    password: Mapped[str] = mapped_column(nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean(), nullable=False)

    favorites = relationship("Favorite", back_populates="user")
    
    def serialize(self):
        return {
            "id": self.id,
            "user_name": self.user_name,
            "full_name": self.full_name,
            "email": self.email,
            # do not serialize the password, its a security breach
            "is_active": self.is_active
        }


class Planet(db.Model):
    __tablename__ = "planet"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(120), unique=True, nullable=False)
    diameter: Mapped[int] = mapped_column(unique=False, nullable=False)
    gravity: Mapped[str] = mapped_column(String(100), nullable=False)
    population: Mapped[int] = mapped_column(nullable=False)
    climate: Mapped[str]= mapped_column(String(100), nullable=False)
    terrain: Mapped[str] = mapped_column(String(100), nullable=False)
    surface_water: Mapped[int] = mapped_column(nullable=False)

    favorites = relationship('Favorite', back_populates="planet")

    def serialize(self):
        return {
            "id": self.id,
            "name": self.name,
            "diameter": self.diameter,
            "gravity": self.gravity,
            "population": self.population,
            "climate": self.climate,
            "terrain": self.terrain,
            "surface_water": self.surface_water
        }

class Vehicle(db.Model):
    __tablename__ = "vehicle"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    model: Mapped[str] = mapped_column(String(100), nullable=False)
    vehicle_class: Mapped[str] = mapped_column(String(100), nullable=False)
    manufacturer: Mapped[str] = mapped_column(String(100), nullable=False)
    length: Mapped[float] = mapped_column(nullable=False)
    cost_in_credits: Mapped[int] = mapped_column(nullable=False)
    crew: Mapped[int] = mapped_column(nullable=False)
    max_atmosphering_speed: Mapped[float] = mapped_column(nullable=False)
    cargo_capacity: Mapped[int] = mapped_column(nullable=False)

    favorites = relationship('Favorite', back_populates="vehicle")

    def serialize(self):
        return {
            "id": self.id,
            "name": self.name,
            "model": self.model,
            "vehicle_class": self.vehicle_class,
            "manufacturer": self.manufacturer,
            "length": self.length,
            "cost_in_credits": self.cost_in_credits,
            "crew": self.crew,
            "max_atmosphering_speed": self.max_atmosphering_speed,
            "cargo_capacity": self.cargo_capacity
        }

class People(db.Model):
    __tablename__ = 'people'
    id: Mapped[int]  = mapped_column(primary_key=True)
    name: Mapped[str]  = mapped_column(String(100), nullable=False)
    birth_year: Mapped[str]  = mapped_column(String(100), nullable=False)
    eye_color: Mapped[str]  = mapped_column(String(100), nullable=False)
    gender: Mapped[str]  = mapped_column(String(100), nullable=False)
    hair_color: Mapped[str]  = mapped_column(String(100), nullable=False)
    height: Mapped[float]  = mapped_column(nullable=False)
    mass: Mapped[float]  = mapped_column(nullable=False)
    skin_color: Mapped[str]  = mapped_column(String(20), nullable=False)

    favorites = relationship('Favorite', back_populates="people")
    
    def serialize(self):
        return {
            "id": self.id,
            "name": self.name,
            "birth_year": self.birth_year,
            "eye_color": self.eye_color,
            "gender": self.gender,
            "hair_color": self.hair_color,
            "height": self.height,
            "mass": self.mass,
            "skin_color": self.skin_color,
        }

class Favorite(db.Model):
    __tablename__ = 'favorite'
    id: Mapped[int]  = mapped_column(primary_key=True)
    user_id:Mapped[int] = mapped_column(ForeignKey('user.id'), nullable=False)
    people_id:Mapped[int] = mapped_column(ForeignKey('people.id'), nullable=True)
    vehicle_id:Mapped[int] = mapped_column(ForeignKey('vehicle.id'), nullable=True)
    planet_id:Mapped[int] = mapped_column(ForeignKey('planet.id'), nullable=True)
    user = relationship("User", back_populates="favorites")
    people = relationship("People", back_populates="favorites")
    vehicle = relationship("Vehicle", back_populates="favorites")
    planet = relationship("Planet", back_populates="favorites")

    def serialize(self):
        return {
        "id": self.id,
        "user_id": self.user_id,
        "people_id": self.people_id,
        "vehicle_id": self.vehicle_id,
        "planet_id": self.planet_id
    }
