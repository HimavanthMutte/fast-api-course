from typing import Annotated, Literal

from fastapi import Cookie, FastAPI, Header, HTTPException, Query, Response
from fastapi.staticfiles import StaticFiles
from pydantic import AfterValidator, BaseModel, Field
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


@app.get(
    "/rooms",
    status_code=200,
    summary="Get all rooms",
    description="Get all rooms with optional search and price filters",
)
def get_rooms(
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
def get_room(room_id: int):
    for room in rooms:
        if room["id"] == room_id:
            return room
    raise HTTPException(status_code=404, detail="Room Not Found")


@app.get("/preferences", status_code=200, summary="Get Preferences")
def get_preferences(response: Response):
    app_cookies = AppCookies()
    response.set_cookie(key="theme", value=app_cookies.theme)
    response.set_cookie(key="lang", value=app_cookies.lang)
    return {"message": "Preferences Set Successfully"}
