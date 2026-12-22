
import React, { useState } from 'react';
import { useNavigate, Link } from 'react-router-dom';

const Dynamic_navigation_bar = () => {

    const [isloggedin, setisloggedin] = useState(false);
    const navigate = useNavigate();

    const handlelogin = () => {
        setisloggedin(true);
        navigate('/user');
    };

    const handlelogout = () => {
        setisloggedin(false);
        navigate('/contact');
    };

    return (
        <div>
            <ul>
                <li>
                    <Link to="/">Home</Link>
                </li>

                {isloggedin ? (
                    <>
                        <li>
                            <Link to="/user">User</Link>
                        </li>

                        <button onClick={handlelogout}>
                            Logout
                        </button>
                    </>
                ) : (
                    <>
                        <li>
                            <Link to="/contact">Contact</Link>
                        </li>

                        <button onClick={handlelogin}>
                            Login
                        </button>
                    </>
                )}
            </ul>
        </div>
    );
};

export default Dynamic_navigation_bar;
