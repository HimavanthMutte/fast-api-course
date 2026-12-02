from datetime import datetime, timedelta, timezone
from typing import Annotated, Literal

import jwt
from fastapi import (
    Cookie,
    Depends,
    FastAPI,
    Header,
    HTTPException,
    Query,
    Request,
    Response,
)
from fastapi.staticfiles import StaticFiles
from pwdlib import PasswordHash
from pydantic import AfterValidator, BaseModel, EmailStr, Field
from pydantic_core import PydanticCustomError

app = FastAPI(
    title="rent-a-room",
    description="Book your room !",
    version="1.0.0",
    contact={"name": "himu", "email": "xyz@gmail.com"},
)


def fail_if_funny(search):
    if search and "lol" in search:
        raise PydanticCustomError(
            "validation_error", "No funny things, Only serious businesses"
        )
    return search


SearchQuery = Annotated[
    str | None, Query(min_length=3, max_length=10), AfterValidator(fail_if_funny)
]

PriceQuery = Annotated[int | None, Query(ge=10, le=10000)]

app.mount("/assets", StaticFiles(directory="assets"), name="assets")

rooms = [
    {
        "id": 1,
        "name": "Cozy Beachfront Villa",
        "price_per_night": 250.00,
        "bedrooms": 3,
        "bathrooms": 2,
        "price": 20000,
    },
    {
        "id": 2,
        "name": "Downtown Modern Loft",
        "price_per_night": 135.50,
        "bedrooms": 1,
        "bathrooms": 1,
        "price": 10000,
    },
    {
        "id": 3,
        "name": "Rustic Mountain Cabin",
        "price_per_night": 180.00,
        "bedrooms": 2,
        "bathrooms": 1,
        "price": 15000,
    },
    {
        "id": 4,
        "name": "Luxury Suburban Estate",
        "price_per_night": 420.00,
        "bedrooms": 5,
        "bathrooms": 4,
        "price": 5000,
    },
    {
        "id": 5,
        "name": "Lakeside Studio Cottage",
        "price_per_night": 95.00,
        "bedrooms": 1,
        "bathrooms": 1,
        "price": 1000,
    },
]


mansions = [
    {
        "id": 1,
        "name": "Grand Seaside Mansion",
        "price_per_night": 1200.00,
        "bedrooms": 8,
        "bathrooms": 6,
        "price": 100000,
    },
    {
        "id": 2,
        "name": "Mountain View Palace",
        "price_per_night": 1500.00,
        "bedrooms": 10,
        "bathrooms": 8,
        "price": 150000,
    },
    {
        "id": 3,
        "name": "Urban Luxury Mansion",
        "price_per_night": 2000.00,
        "bedrooms": 12,
        "bathrooms": 10,
        "price": 200000,
    },
    {
        "id": 4,
        "name": "Sunset Cliff Villa",
        "price_per_night": 1350.00,
        "bedrooms": 7,
        "bathrooms": 6,
        "price": 125000,
    },
    {
        "id": 5,
        "name": "Emerald Forest Estate",
        "price_per_night": 1100.00,
        "bedrooms": 6,
        "bathrooms": 5,
        "price": 95000,
    },
    {
        "id": 6,
        "name": "Royal Palm Manor",
        "price_per_night": 1800.00,
        "bedrooms": 9,
        "bathrooms": 8,
        "price": 175000,
    },
    {
        "id": 7,
        "name": "Crystal Lake Chateau",
        "price_per_night": 1650.00,
        "bedrooms": 8,
        "bathrooms": 7,
        "price": 160000,
    },
    {
        "id": 8,
        "name": "Golden Horizon Residence",
        "price_per_night": 2200.00,
        "bedrooms": 11,
        "bathrooms": 9,
        "price": 225000,
    },
    {
        "id": 9,
        "name": "Silverstone Castle",
        "price_per_night": 2500.00,
        "bedrooms": 14,
        "bathrooms": 12,
        "price": 280000,
    },
    {
        "id": 10,
        "name": "Azure Bay Retreat",
        "price_per_night": 1400.00,
        "bedrooms": 7,
        "bathrooms": 6,
        "price": 130000,
    },
    {
        "id": 11,
        "name": "Whispering Pines Lodge",
        "price_per_night": 950.00,
        "bedrooms": 5,
        "bathrooms": 4,
        "price": 85000,
    },
    {
        "id": 12,
        "name": "Beverly Hills Oasis",
        "price_per_night": 3000.00,
        "bedrooms": 12,
        "bathrooms": 11,
        "price": 350000,
    },
    {
        "id": 13,
        "name": "Sapphire Coast Mansion",
        "price_per_night": 1750.00,
        "bedrooms": 9,
        "bathrooms": 7,
        "price": 170000,
    },
    {
        "id": 14,
        "name": "Highland Crest Estate",
        "price_per_night": 1300.00,
        "bedrooms": 8,
        "bathrooms": 6,
        "price": 115000,
    },
    {
        "id": 15,
        "name": "Ivory Tower Penthouse",
        "price_per_night": 2100.00,
        "bedrooms": 6,
        "bathrooms": 6,
        "price": 210000,
    },
    {
        "id": 16,
        "name": "Velvet Valley Villa",
        "price_per_night": 1250.00,
        "bedrooms": 7,
        "bathrooms": 5,
        "price": 110000,
    },
    {
        "id": 17,
        "name": "Diamond Ridge Palace",
        "price_per_night": 2800.00,
        "bedrooms": 13,
        "bathrooms": 12,
        "price": 320000,
    },
    {
        "id": 18,
        "name": "Coral Reef Sanctuary",
        "price_per_night": 1600.00,
        "bedrooms": 8,
        "bathrooms": 7,
        "price": 155000,
    },
    {
        "id": 19,
        "name": "Autumn Breeze Manor",
        "price_per_night": 1050.00,
        "bedrooms": 6,
        "bathrooms": 5,
        "price": 90000,
    },
    {
        "id": 20,
        "name": "Starlight Summit Mansion",
        "price_per_night": 1950.00,
        "bedrooms": 10,
        "bathrooms": 9,
        "price": 190000,
    },
    {
        "id": 21,
        "name": "Oceanic Pearl Estate",
        "price_per_night": 2300.00,
        "bedrooms": 11,
        "bathrooms": 10,
        "price": 240000,
    },
    {
        "id": 22,
        "name": "Crimson Rose Chateau",
        "price_per_night": 1450.00,
        "bedrooms": 8,
        "bathrooms": 6,
        "price": 140000,
    },
    {
        "id": 23,
        "name": "Majestic Oak Residence",
        "price_per_night": 1150.00,
        "bedrooms": 7,
        "bathrooms": 5,
        "price": 105000,
    },
    {
        "id": 24,
        "name": "Platinum Sands Villa",
        "price_per_night": 2600.00,
        "bedrooms": 12,
        "bathrooms": 10,
        "price": 290000,
    },
    {
        "id": 25,
        "name": "Misty Meadow Lodge",
        "price_per_night": 900.00,
        "bedrooms": 5,
        "bathrooms": 4,
        "price": 80000,
    },
    {
        "id": 26,
        "name": "Imperial Crown Palace",
        "price_per_night": 3200.00,
        "bedrooms": 15,
        "bathrooms": 14,
        "price": 400000,
    },
    {
        "id": 27,
        "name": "Turquoise Lagoon Retreat",
        "price_per_night": 1550.00,
        "bedrooms": 8,
        "bathrooms": 7,
        "price": 145000,
    },
    {
        "id": 28,
        "name": "Cedar Creek Mansion",
        "price_per_night": 1180.00,
        "bedrooms": 6,
        "bathrooms": 5,
        "price": 98000,
    },
    {
        "id": 29,
        "name": "Opal Heights Estate",
        "price_per_night": 1850.00,
        "bedrooms": 9,
        "bathrooms": 8,
        "price": 180000,
    },
    {
        "id": 30,
        "name": "Sunburst Canyon Villa",
        "price_per_night": 1380.00,
        "bedrooms": 7,
        "bathrooms": 6,
        "price": 128000,
    },
    {
        "id": 31,
        "name": "Regal Harbor Manor",
        "price_per_night": 2050.00,
        "bedrooms": 10,
        "bathrooms": 8,
        "price": 205000,
    },
    {
        "id": 32,
        "name": "Serenity Falls Chateau",
        "price_per_night": 1420.00,
        "bedrooms": 7,
        "bathrooms": 6,
        "price": 135000,
    },
    {
        "id": 33,
        "name": "Marble Arch Residence",
        "price_per_night": 2400.00,
        "bedrooms": 11,
        "bathrooms": 10,
        "price": 260000,
    },
    {
        "id": 34,
        "name": "Amber Glow Lodge",
        "price_per_night": 1000.00,
        "bedrooms": 6,
        "bathrooms": 4,
        "price": 88000,
    },
    {
        "id": 35,
        "name": "Celestial Peak Palace",
        "price_per_night": 2900.00,
        "bedrooms": 13,
        "bathrooms": 11,
        "price": 330000,
    },
    {
        "id": 36,
        "name": "Bayside Breeze Mansion",
        "price_per_night": 1620.00,
        "bedrooms": 8,
        "bathrooms": 7,
        "price": 158000,
    },
    {
        "id": 37,
        "name": "Willowbrook Estate",
        "price_per_night": 1120.00,
        "bedrooms": 6,
        "bathrooms": 5,
        "price": 96000,
    },
    {
        "id": 38,
        "name": "Sovereign Sky Villa",
        "price_per_night": 2750.00,
        "bedrooms": 12,
        "bathrooms": 11,
        "price": 310000,
    },
    {
        "id": 39,
        "name": "Tranquil Cove Retreat",
        "price_per_night": 1480.00,
        "bedrooms": 8,
        "bathrooms": 6,
        "price": 142000,
    },
    {
        "id": 40,
        "name": "Heritage Stone Manor",
        "price_per_night": 1280.00,
        "bedrooms": 7,
        "bathrooms": 6,
        "price": 118000,
    },
    {
        "id": 41,
        "name": "Elysian Fields Chateau",
        "price_per_night": 2150.00,
        "bedrooms": 10,
        "bathrooms": 9,
        "price": 215000,
    },
    {
        "id": 42,
        "name": "Pacific Crest Residence",
        "price_per_night": 1900.00,
        "bedrooms": 9,
        "bathrooms": 8,
        "price": 185000,
    },
    {
        "id": 43,
        "name": "Meadowlark Lodge",
        "price_per_night": 980.00,
        "bedrooms": 5,
        "bathrooms": 4,
        "price": 86000,
    },
    {
        "id": 44,
        "name": "Monarch Hill Palace",
        "price_per_night": 3100.00,
        "bedrooms": 14,
        "bathrooms": 13,
        "price": 380000,
    },
    {
        "id": 45,
        "name": "Harborview Haven Mansion",
        "price_per_night": 1520.00,
        "bedrooms": 8,
        "bathrooms": 6,
        "price": 148000,
    },
    {
        "id": 46,
        "name": "Timberline Ridge Estate",
        "price_per_night": 1220.00,
        "bedrooms": 7,
        "bathrooms": 5,
        "price": 108000,
    },
    {
        "id": 47,
        "name": "Cosmopolitan Crown Villa",
        "price_per_night": 2350.00,
        "bedrooms": 11,
        "bathrooms": 9,
        "price": 250000,
    },
    {
        "id": 48,
        "name": "Paradise Palms Retreat",
        "price_per_night": 1700.00,
        "bedrooms": 9,
        "bathrooms": 7,
        "price": 165000,
    },
    {
        "id": 49,
        "name": "Windsor Park Manor",
        "price_per_night": 1320.00,
        "bedrooms": 7,
        "bathrooms": 6,
        "price": 122000,
    },
    {
        "id": 50,
        "name": "Grandeur Summit Castle",
        "price_per_night": 3500.00,
        "bedrooms": 16,
        "bathrooms": 15,
        "price": 450000,
    },
]


class AppCookies(BaseModel):
    theme: Literal["light", "dark"] = "dark"
    lang: Literal["en", "es", "fr", "de", "it"] = "en"


class AppHeaders(BaseModel):
    user_agent: str | None = None


@app.get("/", status_code=200, summary="Get Home Page")
def root(
    app_cookies: Annotated[AppCookies, Cookie()],
    user_agent: Annotated[AppHeaders, Header()],
):

    greetings = {
        "en": "Hello, Welcome to our Room Booking Service!",
        "es": "¡Hola, bienvenido a nuestro servicio de reserva de habitaciones!",
        "fr": "Bonjour, bienvenue dans notre service de réservation de chambres !",
        "de": "Hallo, willkommen bei unserem Zimmerbuchungsservice!",
        "it": "Ciao, benvenuto nel nostro servizio di prenotazione camere!",
    }

    greeting = greetings.get(app_cookies.lang or "en", greetings["en"])

    return {"message": greeting, "user_agent": user_agent}


def token_check(request: Request):
    headers = request.headers
    authorization_headers = headers.get("Authorization")
    if not authorization_headers or not authorization_headers.startswith("Bearer "):
        raise HTTPException(
            status_code=401, detail="Authorization header missing or invalid"
        )
    token = authorization_headers.split(" ")[1]
    payload = None
    try:
        payload = jwt.decode(token, "MY_SECRET", algorithms=["HS256"])
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token has expired")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token")
    except Exception as e:
        raise HTTPException(status_code=401, detail=str(e))
    print(payload)
    return payload


@app.get("/mansions")
def get_mansions_pagination(
    payload: Annotated[dict, Depends(token_check)],
    page: int = Query(default=1, ge=1),
    limit: int = Query(default=10, ge=1),
):
    start_index = (page - 1) * limit
    end_index = start_index + limit
    requested_data = mansions[start_index:end_index]
    return requested_data


@app.get(
    "/rooms",
    status_code=200,
    summary="Get all rooms",
    description="Get all rooms with optional search and price filters",
)
def get_rooms(
    payload: Annotated[dict, Depends(token_check)],
    search: SearchQuery = None,
    max_price: PriceQuery = None,
):
    results = rooms.copy()

    if search:
        results = [room for room in results if search.lower() in room["name"].lower()]

    if max_price is not None:
        results = [room for room in results if room["price"] <= max_price]

    return results


@app.get(
    "/rooms/{room_id}",
    status_code=200,
    summary="Get a specific room",
    description="Get details of a room by its ID",
)
def get_room(payload: Annotated[dict, Depends(token_check)], room_id: int):
    for room in rooms:
        if room["id"] == room_id:
            return room
    raise HTTPException(status_code=404, detail="Room Not Found")


users = [
    {
        "username": "alice_w",
        "email": "alice.w@example.com",
        "password": "$argon2id$v=19$m=65536,t=3,p=4$xZ8ltyXW4GyVEKjJvXpmaw$Dq/ea8mMPeAzQUmku4e++8HvKkpgPRitEu+lbmL/v4I",
    },
    {
        "username": "bob_miller",
        "email": "bob.miller@example.com",
        "password": "$argon2id$v=19$m=65536,t=3,p=4$gBY2poIkGn5k2fbUzjwhwg$zhm8zrJ35xTi1ORFpVghytqb/jfGFhkPH3K5XzrRh2s",
    },
    {
        "username": "charlie_k",
        "email": "charlie.k@example.com",
        "password": "$argon2id$v=19$m=65536,t=3,p=4$YLV+Z8KW0hF0E+L8NUC3DQ$bGfZGIIJUgHs8ECQ4PZ0fDzM5CqXUw2g7kCb5wTLnHE",
    },
    {
        "username": "diana_prince",
        "email": "diana.prince@example.com",
        "password": "$argon2id$v=19$m=65536,t=3,p=4$qC2ifeBIaogvAQx4OyOnsQ$CZEA4xZ0iyIlb2D8IfQ8wCS4aEQaDgV+X/Ojb1GU5JM",
    },
    {
        "username": "evan_stone",
        "email": "evan.stone@example.com",
        "password": "$argon2id$v=19$m=65536,t=3,p=4$SvjkZ3B+gLgYYhB6muQYGg$vArBb7ljNEslLR39k5Y1NJaPh3DeKkMm7wwTU77vLOs",
    },
]


class User(BaseModel):
    username: str = Field(min_length=3, max_length=15)
    email: EmailStr
    password: str = Field(min_length=8, max_length=20)


password_hasher = PasswordHash.recommended()


@app.post("/register", status_code=201)
def register(user_details: User):
    for user in users:
        if user.get("username") == user_details.username:
            raise HTTPException(status_code=400, detail="username already taken")
        if user.get("email") == user_details.email:
            raise HTTPException(status_code=400, detail="email already registered")
    hashed_password = password_hasher.hash(user_details.password)

    user_details.password = hashed_password

    users.append(user_details.model_dump())
    print(users[-1])
    return {"message": "User Added Successfully"}


# two methods - encode() , decode()


@app.post("/login", status_code=200)
def login(
    user_details: User,
):  # it is better to remove vaidation here for User Class or maybe good which reduces db logic searching
    for user in users:
        if (
            user.get("username") == user_details.username
            or user.get("email") == user_details.email
        ):
            stored_password = user.get("password")
            is_valid = (
                password_hasher.verify(user_details.password, stored_password)
                if stored_password is not None
                else False
            )
            if not is_valid:
                raise HTTPException(
                    status_code=400, detail="Username or Password incorrect"
                )
            else:
                payload: dict[str, str | int] = dict[str, str | int](user)
                del payload["password"]
                # import daatetime,timedelta
                payload["exp"] = int(
                    (datetime.now(timezone.utc) + timedelta(hours=1)).timestamp()
                )
                token = jwt.encode(payload, "MY_SECRET")
                return {"message": "Login Succeeded", "token": token}
    raise HTTPException(status_code=400, detail="User not found")


@app.get("/preferences", status_code=200, summary="Get Preferences")
def get_preferences(response: Response):
    app_cookies = AppCookies()
    response.set_cookie(key="theme", value=app_cookies.theme)
    response.set_cookie(key="lang", value=app_cookies.lang)
    return {"message": "Preferences Set Successfully"}
