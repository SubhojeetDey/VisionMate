from fastapi import FastAPI,Depends,Response
from sqlalchemy.orm import Session
import schemas,models
from database import SessionLocal,engine

app = FastAPI()

models.Base.metadata.create_all(engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

#Create operation for ride request.
@app.post('/rides/book_ride')
async def book_ride(request:schemas.ride_request,db:Session = Depends(get_db)):
    new_ride_request = models.ride_request(
        user_id = request.user_id,
        name = request.name,
        phone_no = request.phone_no,
        adress = request.adress,
        location = request.location,
    )
    db.add(new_ride_request)
    db.commit()
    db.refresh(new_ride_request)

#Show all the requests.
@app.get('/rides/show_all')
async def show_all_requests(db: Session = Depends(get_db)):
    rides = db.query(models.ride_request).all()
    return rides

#live location sharing.
@app.post('/location/live')
async def live_locaton(request:schemas.Location,db: Session = Depends(get_db)):
    location = models.Location(
        location = request.location,
        user_id = request.user_id,
    )
    db.add(location)
    db.commit()
    db.refresh(location)

#get live location.
@app.get('/location/show',response_model=schemas.Location)
async def location(id : str,db: Session = Depends(get_db)):
    return db.query(models.Location).filter(models.Location.user_id == id).first()

#update live location.
@app.put('/location/update')
async def location_update(request:schemas.updateLocation,user_id:str,db: Session = Depends(get_db)):
    db.query(models.Location).filter(models.Location.user_id == user_id).update({
        'location':request.location,
    })
    db.commit()
