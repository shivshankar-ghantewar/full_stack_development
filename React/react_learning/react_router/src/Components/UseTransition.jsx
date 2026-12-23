import React, { useState, useTransition } from "react";

const UseTransition = () => {
  const [search, setsearch] = useState("");
  const [result, setresult] = useState("");

  const [ispending, startTransition] = useTransition();

  const handlesearch = (e) => {
    const value = e.target.value;

    // Urgent update
    setsearch(value);

    // Non-urgent update
    startTransition(() => {
      setresult(value);
    });
  };

  return (
    <div>
      <input type="text" onChange={handlesearch} value={search} />

      {ispending && <p>Updating...</p>}

      <h3>Search: {result}</h3>
    </div>
  );
};

export default UseTransition;
