describe('Hello World Test', () => {
    it('验证应用程序的某些功能', () => {
        cy.visit('http://localhost:3000');
        cy.contains('Hello World').should('be.visible');
    });
});