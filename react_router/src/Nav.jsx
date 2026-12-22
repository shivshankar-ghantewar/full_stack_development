
import React from 'react'
import { NavLink } from 'react-router'

const Nav = () => {
    return (
        <div style={{backgroundColor:'pink',fontSize:'20px',fontWeight:'bold'}}>
            <ul className="nav nav-pills w-100  justify-content-center">
                <li className="nav-item">
                    <NavLink style={({isActive})=>({
                        color:isActive? 'white':'blue',
                        backgroundColor: isActive? 'blue':'pink'
                    })} className="nav-link" to={'/'}>Home</NavLink>
                </li>
                <li className="nav-item">
                    <NavLink style={({isActive})=>({
                        color:isActive? 'white':'blue',
                        backgroundColor: isActive? 'blue':'pink'
                    })} className="nav-link" to={'/about'}>About</NavLink>
                </li>
                <li className="nav-item">
                    <NavLink style={({isActive})=>({
                        color:isActive? 'white':'blue',
                        backgroundColor: isActive? 'blue':'pink'
                    })} className="nav-link" to={'/contact'}>Contact</NavLink>
                </li> 

                <li className="nav-item">
                    <NavLink style={({isActive})=>({
                        color:isActive? 'white':'blue',
                        backgroundColor: isActive? 'blue':'pink'
                    })} className="nav-link" to={'/user'}>User</NavLink>
                </li>

                <li className="nav-item">
                    <NavLink style={({isActive})=>({
                        color:isActive? 'white':'blue',
                        backgroundColor: isActive? 'blue':'pink'
                    })} className="nav-link" to={'/shop'}>shop</NavLink>
                </li>

            </ul>
        </div>
    )
}

export default Nav
