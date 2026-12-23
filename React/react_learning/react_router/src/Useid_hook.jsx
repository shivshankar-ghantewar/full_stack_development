import React, { useId } from "react";

const Useid_hook = () => {
  const fruits = ["apple", "banana", "grape", "guava", "orange"];
 

  function Item({ name }) {
    const id = useId();
    return (
      <div>
        <span>
          Name= {name} and id={id}
        </span>
      </div>
    );
  }

  return (
    <div>
      {fruits.map((d) => (
        <Item name={d} key={d} />
      ))}
    </div>
  );
};

export default Useid_hook;
