import React from 'react';
import { Link, Outlet } from 'react-router-dom';

const Shop = () => {
    return (
        <div>
            <h1>Shop Page</h1>

            <ul>
                <li><Link to="img">Img</Link></li>
                <li><Link to="buy">Buy</Link></li>
            </ul>

            <Outlet />
        </div>
    );
};

export default Shop;