import React from 'react';
import { Link, Outlet } from 'react-router-dom';

const Img = () => {
    return (
        <div>
            <h2>Image Page</h2>

            <ul>
                <li><Link to="gallery">Gallery</Link></li>
                <li><Link to="event">Event</Link></li>
            </ul>

            <Outlet />
        </div>
    );
};

export default Img;