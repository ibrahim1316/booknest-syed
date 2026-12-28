
function MyBorrowings() {
  const borrowings = [
    {
      id: 1,
      book: "Clean Code",
      borrowed_date: "2026-12-10",
      due_date: "2026-12-25",
      status: "Overdue",
    },
    {
      id: 2,
      book: "Atomic Habits",
      borrowed_date: "2026-12-20",
      due_date: "2027-01-05",
      status: "Active",
    },
  ];

  return (
    <div>
      <h1>My Borrowings</h1>

      {borrowings.length === 0 ? (
        <p>You have no borrowing records.</p>
      ) : (
        <div>
          {borrowings.map((record) => (
            <div key={record.id}>
              <h3>{record.book}</h3>
              <p>Borrowed Date: {record.borrowed_date}</p>
              <p>Due Date: {record.due_date}</p>
              <p>Status: {record.status}</p>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}

export default MyBorrowings;
