import React from 'react'

import Products from './components/Products'
import Cart from './components/Cart'

const App = () => {

    return (

        <div>

            <h1>Redux Toolkit Shopping Cart</h1>

            <Products />

            <hr />

            <Cart />

        </div>

    )
}

export default App