# Overview

People book a meeting room from the web page. The page calls the API, which owns rooms and bookings.

- A room cannot be booked twice for the same time. The API enforces this, not the page.
- Order of work: the API first, then the booking page, then a weekly view.
