
import React from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';

import Home from './Home';
import About from './About';
import Contact from './Contact';
import User from './User';
import Dynamic_routing from './Dynamic_routing';

import Shop from './Shop';
import Img from './Img';
import Buy from './Buy';
import Gallery from './Gallery';
import Event from './Event';

const App = () => {
  return (
    <div className="container-fluid p-0">
      <Router>
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/about" element={<About />} />
          <Route path="/contact" element={<Contact />} />
          <Route path="/user" element={<User />} />
          <Route path="/user/:slug" element={<Dynamic_routing />} />
          {/* Nested Routes */}
          <Route path="/shop" element={<Shop />}>
            <Route path="img" element={<Img />}>
              <Route path="gallery" element={<Gallery />} />
              <Route path="event" element={<Event />} />
            </Route>
            <Route path="buy" element={<Buy />} />
          </Route>
        </Routes>
      </Router>
    </div>
  );
};

export default App;
