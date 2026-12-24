import Layout from "./components/Layout";
import BookCard from "./components/BookCard";
function App(){

  const books = [
    {
            id: 1,
            title: "Atomic Habits",
            author: "James Clear",
            isbn: "9780735211292",
            availableCopies: 5
        },
        {
            id: 2,
            title: "The Alchemist",
            author: "Paulo Coelho",
            isbn: "9780061122415",
            availableCopies: 3
        },
        {
            id: 3,
            title: "Clean Code",
            author: "Robert C. Martin",
            isbn: "9780132350884",
            availableCopies: 2
        },
        {
            id: 4,
            title: "The Pragmatic Programmer",
            author: "Andrew Hunt",
            isbn: "9780135957059",
            availableCopies: 4
        }
  ];

  return (
    <Layout>
      <section className="home">
        <h1>Welcome to BookNest</h1>
        <p>Explore our book collection.</p>

        <div className="book-list">
          {books.map((book) => (
            <BookCard 
              key={books.id}
              book={book}
              />
          ))}
        </div>
      </section>
    </Layout>
  );
}

export default App;
